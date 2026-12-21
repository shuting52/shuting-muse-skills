from pathlib import Path
import argparse
import subprocess
import tempfile
import shutil
import json

parser = argparse.ArgumentParser(
    description="Assemble approved 10-shot cinematic film."
)

parser.add_argument("--input", required=True)
parser.add_argument("--project", choices=["A", "B", "C"], required=True)
parser.add_argument("--audio", required=True)
parser.add_argument("--output", required=True)

args = parser.parse_args()

if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
    raise SystemExit("FFmpeg and ffprobe are required.")

folder = Path(args.input).resolve()
audio = Path(args.audio).resolve()
output = Path(args.output).resolve()

if not audio.is_file():
    raise SystemExit("Approved mixed audio file is missing.")

if output.exists():
    raise SystemExit("Output already exists; choose another name.")

output.parent.mkdir(parents=True, exist_ok=True)

durations = [2, 3, 3, 3, 3, 3, 3, 3, 4, 3]


def run(cmd):
    subprocess.run(cmd, check=True)


def duration(path):
    result = subprocess.run([
        "ffprobe", "-v", "error",
        "-show_entries", "format=duration",
        "-of", "json", str(path)
    ], check=True, capture_output=True, text=True)

    return float(json.loads(result.stdout)["format"]["duration"])


if duration(audio) < 29.99:
    raise SystemExit("Mixed audio must be at least 30 seconds.")

with tempfile.TemporaryDirectory() as tmp:
    tmp = Path(tmp)
    parts = []

    for i, seconds in enumerate(durations, 1):
        source = folder / f"{args.project}{i:02d}.mp4"

        if not source.is_file():
            raise SystemExit(f"Missing shot: {source}")

        if duration(source) + 0.01 < seconds:
            raise SystemExit(f"Shot too short: {source}")

        target = tmp / f"shot_{i:02d}.mp4"

        run([
            "ffmpeg", "-v", "error",
            "-i", str(source),
            "-vf",
            "scale=1920:1080:force_original_aspect_ratio=increase,"
            "crop=1920:1080,setsar=1,fps=24,format=yuv420p",
            "-frames:v", str(seconds * 24),
            "-an", "-c:v", "libx264",
            "-crf", "14", "-preset", "medium",
            str(target)
        ])

        parts.append(target)

    listing = tmp / "shots.txt"

    listing.write_text(
        "".join(
            "file '" + p.name + "'" + chr(10)
            for p in parts
        ),
        encoding="utf-8"
    )

    run([
        "ffmpeg", "-v", "error",
        "-f", "concat", "-safe", "0",
        "-i", str(listing),
        "-i", str(audio),
        "-map", "0:v:0",
        "-map", "1:a:0",
        "-c:v", "libx264",
        "-crf", "16",
        "-preset", "slow",
        "-pix_fmt", "yuv420p",
        "-r", "24",
        "-frames:v", "720",
        "-c:a", "aac",
        "-b:a", "320k",
        "-ar", "48000",
        "-t", "30",
        "-movflags", "+faststart",
        str(output)
    ])

check = subprocess.run([
    "ffprobe", "-v", "error",
    "-select_streams", "v:0",
    "-count_frames",
    "-show_entries",
    "stream=width,height,nb_read_frames,avg_frame_rate",
    "-of", "json",
    str(output)
], check=True, capture_output=True, text=True)

info = json.loads(check.stdout)["streams"][0]

print(json.dumps(info, indent=2))

if (
    info.get("width") != 1920
    or info.get("height") != 1080
    or int(info.get("nb_read_frames", 0)) != 720
):
    raise SystemExit("Technical validation failed. Review output.")

print("Basic assembly complete:", output)
print("Manual review of picture, audio and subtitles is required.")
