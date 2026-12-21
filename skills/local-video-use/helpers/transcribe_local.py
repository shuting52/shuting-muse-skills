"""Transcribe a video locally with sherpa-onnx + SenseVoiceSmall (free, offline).

Drop-in replacement for transcribe.py (ElevenLabs Scribe): same CLI, same
output location, same JSON shape ({words: [{text, start, end, type,
speaker_id}]}) so pack_transcripts.py and the rest of video-use work
unchanged. No API key, no upload, no per-minute cost.

Differences vs Scribe, stated plainly:
- Languages: zh / yue / en / ja / ko only (SenseVoiceSmall).
- No speaker diarization: every word is speaker_0. Multi-speaker takes
  will not be split by speaker.
- Audio events: only the segment-level event tag SenseVoice reports
  (e.g. laughter / applause), not per-word events.
- Filler words: SenseVoice tends to keep spoken fillers in Chinese, but
  it is not guaranteed verbatim the way Scribe's verbatim mode is.

Usage:
    .venv/bin/python helpers/transcribe_local.py <video_path>
    .venv/bin/python helpers/transcribe_local.py <video_path> --language zh
    .venv/bin/python helpers/transcribe_local.py <video_path> --edit-dir /custom/edit
"""

from __future__ import annotations

import argparse
import array
import json
import subprocess
import sys
import tempfile
import time
import wave
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
MODEL_DIR = SKILL_DIR / "models" / "sherpa-onnx-sense-voice-zh-en-ja-ko-yue-int8-2025-09-09"
VAD_MODEL = SKILL_DIR / "models" / "silero_vad.onnx"
SAMPLE_RATE = 16000


def extract_audio(video_path: Path, dest: Path, audio_track: int = 0) -> None:
    cmd = [
        "ffmpeg", "-y", "-i", str(video_path),
        "-map", f"0:a:{audio_track}",
        "-vn", "-ac", "1", "-ar", str(SAMPLE_RATE), "-c:a", "pcm_s16le",
        str(dest),
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def read_wav(path: Path) -> list[float]:
    with wave.open(str(path), "rb") as w:
        if w.getframerate() != SAMPLE_RATE or w.getnchannels() != 1:
            raise RuntimeError(f"expected 16kHz mono wav, got {w.getframerate()}Hz x{w.getnchannels()}")
        frames = w.readframes(w.getnframes())
    return [x / 32768.0 for x in array.array("h", frames)]


def vad_segments(samples: list[float]) -> list[tuple[float, list[float]]]:
    """Split into speech segments with Silero VAD. Returns (start_sec, samples)."""
    import sherpa_onnx

    config = sherpa_onnx.VadModelConfig()
    config.silero_vad.model = str(VAD_MODEL)
    config.silero_vad.min_silence_duration = 0.4
    config.silero_vad.min_speech_duration = 0.2
    config.silero_vad.max_speech_duration = 25.0
    config.sample_rate = SAMPLE_RATE
    vad = sherpa_onnx.VoiceActivityDetector(config, buffer_size_in_seconds=120)

    segments: list[tuple[float, list[float]]] = []

    def drain() -> None:
        while not vad.empty():
            seg = vad.front
            segments.append((seg.start / SAMPLE_RATE, list(seg.samples)))
            vad.pop()

    window = 512
    for i in range(0, len(samples), window):
        vad.accept_waveform(samples[i:i + window])
        drain()
    vad.flush()
    drain()
    return segments


def tokens_to_words(tokens, timestamps, offset: float, seg_end: float) -> list[dict]:
    """SenseVoice tokens -> Scribe-shaped word entries.

    CJK tokens are single characters and stay token-level (cut precision).
    Latin subword tokens are merged into words (a leading space starts a
    new word). End time is the next token's start.
    """
    words: list[dict] = []
    for i, (tok, ts) in enumerate(zip(tokens, timestamps)):
        start = offset + float(ts)
        end = offset + float(timestamps[i + 1]) if i + 1 < len(timestamps) else min(seg_end, start + 0.4)
        if end <= start:
            end = start + 0.05
        text = tok.strip()
        if not text:
            continue
        is_cjk = any("\u4e00" <= ch <= "\u9fff" or "\u3040" <= ch <= "\u30ff" or "\uac00" <= ch <= "\ud7a3" for ch in text)
        starts_word = tok.startswith(" ") or not words
        if not is_cjk and not starts_word and words and words[-1].get("_latin"):
            words[-1]["text"] += text
            words[-1]["end"] = round(end, 3)
            continue
        words.append({
            "text": text,
            "start": round(start, 3),
            "end": round(end, 3),
            "type": "word",
            "speaker_id": "speaker_0",
            "_latin": not is_cjk,
        })
    for w in words:
        w.pop("_latin", None)
    return words


def transcribe_samples(samples: list[float], language: str | None) -> dict:
    import sherpa_onnx

    recognizer = sherpa_onnx.OfflineRecognizer.from_sense_voice(
        model=str(MODEL_DIR / "model.int8.onnx"),
        tokens=str(MODEL_DIR / "tokens.txt"),
        num_threads=2,
        language=language or "auto",
        use_itn=True,
    )
    segments = vad_segments(samples)
    if not segments:  # no speech found by VAD: try the whole file in 25s chunks
        step = 25 * SAMPLE_RATE
        segments = [(i / SAMPLE_RATE, samples[i:i + step]) for i in range(0, len(samples), step)]

    all_words: list[dict] = []
    texts: list[str] = []
    detected_lang = None
    for seg_start, seg_samples in segments:
        stream = recognizer.create_stream()
        stream.accept_waveform(SAMPLE_RATE, seg_samples)
        recognizer.decode_stream(stream)
        result = stream.result
        if result.text.strip():
            texts.append(result.text.strip())
        if detected_lang is None and result.lang:
            detected_lang = result.lang.strip("<|>")
        seg_end = seg_start + len(seg_samples) / SAMPLE_RATE
        event = (result.event or "").strip("<|>")
        if event and event not in ("Speech", "BGM"):
            all_words.append({
                "text": f"({event.lower()})",
                "start": round(seg_start, 3),
                "end": round(min(seg_end, seg_start + 0.5), 3),
                "type": "audio_event",
                "speaker_id": "speaker_0",
            })
        all_words.extend(tokens_to_words(result.tokens, result.timestamps, seg_start, seg_end))

    all_words.sort(key=lambda w: w["start"])
    return {
        "text": " ".join(texts),
        "language_code": language or detected_lang or "auto",
        "words": all_words,
        "engine": "sherpa-onnx SenseVoiceSmall int8 (local, free)",
    }


def transcript_path(edit_dir: Path, video: Path, audio_track: int = 0) -> Path:
    suffix = "" if audio_track == 0 else f".track{audio_track}"
    return edit_dir / "transcripts" / f"{video.stem}{suffix}.json"


def main() -> None:
    ap = argparse.ArgumentParser(description="Transcribe locally with SenseVoice (free ElevenLabs replacement)")
    ap.add_argument("video", type=Path, help="Path to video/audio file")
    ap.add_argument("--edit-dir", type=Path, default=None)
    ap.add_argument("--language", type=str, default=None,
                    help="zh / yue / en / ja / ko. Omit to auto-detect.")
    ap.add_argument("--num-speakers", type=int, default=None,
                    help="Accepted for CLI compatibility; local engine has no diarization.")
    ap.add_argument("--audio-track", type=int, default=0)
    args = ap.parse_args()

    if not (MODEL_DIR / "model.int8.onnx").exists() or not VAD_MODEL.exists():
        sys.exit(f"model missing under {SKILL_DIR / 'models'} - see SOURCE.md")
    video = args.video.resolve()
    if not video.exists():
        sys.exit(f"video not found: {video}")
    if args.num_speakers and args.num_speakers > 1:
        print("note: local engine has no speaker diarization; all words tagged speaker_0")

    edit_dir = (args.edit_dir or (video.parent / "edit")).resolve()
    out_path = transcript_path(edit_dir, video, args.audio_track)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    if out_path.exists():
        print(f"cached: {out_path.name}")
        return

    t0 = time.time()
    with tempfile.TemporaryDirectory() as tmp:
        audio = Path(tmp) / f"{video.stem}.wav"
        extract_audio(video, audio, args.audio_track)
        samples = read_wav(audio)
    duration = len(samples) / SAMPLE_RATE
    print(f"  transcribing {video.name} locally ({duration:.1f}s audio)", flush=True)
    payload = transcribe_samples(samples, args.language)
    out_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    dt = time.time() - t0
    print(f"  saved: {out_path.name} in {dt:.1f}s (RTF {dt / max(duration, 0.1):.2f})")
    print(f"    words: {len(payload['words'])}  language: {payload['language_code']}")
    print(f"    text: {payload['text'][:120]}")


if __name__ == "__main__":
    main()
