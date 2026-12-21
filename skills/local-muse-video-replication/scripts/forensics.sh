#!/usr/bin/env bash
# Muse 视频 1比1复刻取证脚本
# 用法: bash forensics.sh source.mp4 out/
# 产出: probe.txt / first_frame_clean.png / contact_sheet.jpg
#       grid_first.png / grid_mid.png / audio_16k.wav
set -euo pipefail

SRC="${1:-}"
OUT="${2:-out}"

if [ -z "$SRC" ] || [ ! -f "$SRC" ]; then
  echo "用法: bash forensics.sh source.mp4 out/" >&2
  exit 1
fi

mkdir -p "$OUT"

# 1. 硬数：宽、高、帧率、精确时长
ffprobe -v error -select_streams v:0 \
  -show_entries stream=width,height,r_frame_rate \
  -show_entries format=duration -of default=nw=1 "$SRC" | tee "$OUT/probe.txt"

# 时长（秒，保留两位），用于算中间帧
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$SRC")
MID=$(awk -v d="$DUR" 'BEGIN{printf "%.2f", d/2}')

# 2. 首帧 + 接触表
ffmpeg -y -v error -ss 0.0 -i "$SRC" -frames:v 1 "$OUT/first_frame_clean.png"
ffmpeg -y -v error -i "$SRC" -vf "fps=2,scale=360:-1,tile=4x3" -frames:v 1 "$OUT/contact_sheet.jpg"

# 3. 10% 网格关键帧：首帧 + 中间帧
ffmpeg -y -v error -ss 0.0 -i "$SRC" -vf "drawgrid=w=iw/10:h=ih/10:t=2:c=white@0.6" -frames:v 1 "$OUT/grid_first.png"
ffmpeg -y -v error -ss "$MID" -i "$SRC" -vf "drawgrid=w=iw/10:h=ih/10:t=2:c=white@0.6" -frames:v 1 "$OUT/grid_mid.png"

# 4. 16k 单声道音轨
ffmpeg -y -v error -i "$SRC" -vn -ac 1 -ar 16000 "$OUT/audio_16k.wav"

echo "完成: $OUT/ (时长 ${DUR}s, 中间帧 ${MID}s)"
ls -lh "$OUT/"
