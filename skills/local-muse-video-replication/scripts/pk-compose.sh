#!/usr/bin/env bash
# 双屏 PK 拼屏：左右两条 9:16 单人视频 -> 1080x1920，中央 4px 白线，可选透明 HUD 与 BGM
# 用法: bash pk-compose.sh <left.mp4> <right.mp4> <out.mp4> [hud.png|-] [bgm.mp3|-]
# 教程原命令左右各 540 无缝无白线；本脚本各 538 + 4px 白线 = 1080，时长按左路探测。
set -euo pipefail

if [ "${1:-}" = "--help" ] || [ "${1:-}" = "-h" ] || [ $# -lt 3 ]; then
  echo "用法: bash pk-compose.sh <left.mp4> <right.mp4> <out.mp4> [hud.png|-] [bgm.mp3|-]"
  echo "  hud: 1080x1920 透明 PNG（血条/弹幕，中间 y=240..1500 透明），- 表示不加"
  echo "  bgm: 替换音轨的 mp3，- 表示保留左路音轨（左路无音轨则无声）"
  exit 0
fi

LEFT="$1"; RIGHT="$2"; OUT="$3"; HUD="${4:--}"; BGM="${5:--}"
for f in "$LEFT" "$RIGHT"; do [ -f "$f" ] || { echo "找不到: $f" >&2; exit 1; }; done

DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$LEFT")
[ -n "$DUR" ] || DUR=10

INPUTS=(-i "$LEFT" -i "$RIGHT")
# 左右各 538 贴到 1080 宽白底：左 x=0、右 x=542，中间留 4px 白线
FC="[0:v]scale=538:1260:force_original_aspect_ratio=increase,crop=538:1260,setsar=1[left];"
FC+="[1:v]scale=538:1260:force_original_aspect_ratio=increase,crop=538:1260,setsar=1[right];"
FC+="color=c=white:s=1080x1260:d=${DUR}:r=24[line];"
FC+="[line][left]overlay=0:0[tmp];[tmp][right]overlay=542:0[duo];"
FC+="color=c=#0c0e16:s=1080x1920:d=${DUR}:r=24[bg];"
FC+="[bg][duo]overlay=0:240[stage]"

IDX=2
if [ "$HUD" != "-" ]; then
  [ -f "$HUD" ] || { echo "找不到: $HUD" >&2; exit 1; }
  INPUTS+=(-i "$HUD")
  FC+=";[stage][${IDX}:v]overlay=0:0[vout]"
  IDX=$((IDX+1))
else
  FC+=";[stage]null[vout]"
fi

if [ "$BGM" != "-" ]; then
  [ -f "$BGM" ] || { echo "找不到: $BGM" >&2; exit 1; }
  INPUTS+=(-i "$BGM")
  exec ffmpeg -y -v error "${INPUTS[@]}" -filter_complex "$FC" \
    -map "[vout]" -map "${IDX}:a" -c:v libx264 -crf 18 -pix_fmt yuv420p \
    -c:a aac -b:a 192k -shortest "$OUT"
elif ffprobe -v error -select_streams a -show_entries stream=index -of csv=p=0 "$LEFT" | grep -q .; then
  exec ffmpeg -y -v error "${INPUTS[@]}" -filter_complex "$FC" \
    -map "[vout]" -map 0:a -c:v libx264 -crf 18 -pix_fmt yuv420p \
    -c:a aac -b:a 192k -shortest "$OUT"
else
  exec ffmpeg -y -v error "${INPUTS[@]}" -filter_complex "$FC" \
    -map "[vout]" -an -c:v libx264 -crf 18 -pix_fmt yuv420p -shortest "$OUT"
fi
