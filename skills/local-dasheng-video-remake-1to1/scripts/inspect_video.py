#!/usr/bin/env python3
"""Measure a reference video before writing a 1:1 remake prompt.

Outputs hard numbers only: duration, dimensions, fps, a contact sheet,
a clean first frame, and audio beat peaks. Never estimate by eye.

Usage: python3 inspect_video.py <video.mp4> [--out DIR]
Requires ffmpeg/ffprobe on PATH. Python standard library only.
"""
import argparse
import json
import math
import os
import struct
import subprocess
import sys
import wave


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"command failed: {' '.join(cmd)}\n{r.stderr[-500:]}")
    return r.stdout


def probe(path):
    out = run([
        "ffprobe", "-v", "quiet", "-print_format", "json",
        "-show_format", "-show_streams", path,
    ])
    data = json.loads(out)
    video = next((s for s in data["streams"] if s["codec_type"] == "video"), {})
    audio = next((s for s in data["streams"] if s["codec_type"] == "audio"), None)
    fps = 0.0
    rate = video.get("r_frame_rate", "0/1")
    num, _, den = rate.partition("/")
    if den and float(den):
        fps = float(num) / float(den)
    return {
        "duration_s": round(float(data["format"]["duration"]), 3),
        "width": video.get("width"),
        "height": video.get("height"),
        "fps": round(fps, 2),
        "has_audio": audio is not None,
    }


def contact_sheet(path, out_dir, duration):
    sheet = os.path.join(out_dir, "contact_sheet.png")
    cols = 4
    rows = max(1, math.ceil(duration * 2 / cols))
    run([
        "ffmpeg", "-y", "-v", "error", "-i", path,
        "-vf", f"fps=2,scale=360:-1,tile={cols}x{rows}",
        "-frames:v", "1", sheet,
    ])
    return sheet


def first_frame(path, out_dir):
    frame = os.path.join(out_dir, "first_frame_clean.png")
    run([
        "ffmpeg", "-y", "-v", "error", "-i", path,
        "-vf", "select='eq(n\\,0)'", "-frames:v", "1", frame,
    ])
    return frame


def audio_peaks(path, out_dir):
    """Extract 16kHz mono WAV, return strong-beat timestamps and rough BPM."""
    wav_path = os.path.join(out_dir, "audio_16k.wav")
    run([
        "ffmpeg", "-y", "-v", "error", "-i", path,
        "-vn", "-ac", "1", "-ar", "16000", wav_path,
    ])
    with wave.open(wav_path, "rb") as w:
        n = w.getnframes()
        raw = w.readframes(n)
        rate = w.getframerate()
    samples = struct.unpack(f"<{n}h", raw[: n * 2])
    # Energy envelope in 25ms windows.
    win = int(rate * 0.025)
    env = []
    for i in range(0, len(samples) - win, win):
        chunk = samples[i : i + win]
        env.append(math.sqrt(sum(s * s for s in chunk) / win))
    if not env:
        return {"bpm": None, "strong_beats_s": []}
    # Onset strength = positive energy jump.
    onset = [0.0] + [max(0.0, env[i] - env[i - 1]) for i in range(1, len(env))]
    peak = max(onset) or 1.0
    beats = []
    last = -10
    for i, v in enumerate(onset):
        if v > 0.55 * peak and i - last >= 8:  # >=200ms apart
            beats.append(round(i * 0.025, 2))
            last = i
    bpm = None
    if len(beats) >= 3:
        gaps = [beats[i + 1] - beats[i] for i in range(len(beats) - 1)]
        gaps.sort()
        median = gaps[len(gaps) // 2]
        if median > 0:
            bpm = round(60.0 / median)
    return {"bpm": bpm, "strong_beats_s": beats}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("video")
    ap.add_argument("--out", default="inspect-out")
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)
    info = probe(args.video)
    info["contact_sheet"] = contact_sheet(args.video, args.out, info["duration_s"])
    info["first_frame"] = first_frame(args.video, args.out)
    if info["has_audio"]:
        info.update(audio_peaks(args.video, args.out))
    info["segments_needed"] = math.ceil(info["duration_s"] / 10)
    info["native_cap_note"] = "Muse video caps at 720p/24fps, 10s per segment"
    print(json.dumps(info, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
