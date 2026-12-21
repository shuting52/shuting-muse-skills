# 生产管线

以下全部参数均为实测跑通值，照抄即可。

## 1. AI 生图（三张，16:9，写实风）

用 `media.generate_image`，每张单独一次调用。提示词模板（按需替换职业/人物特征）：

- **专业人士**：`Photorealistic portrait of a deadpan middle-aged Chinese male lawyer wearing a dark suit and tie, sitting in a law office with wooden bookshelves full of law books behind him, arms crossed, unimpressed resigned expression, warm office lighting, wide 16:9 composition, no text, no watermark`
- **咨询者**：`Photorealistic portrait of a comedic worried middle-aged Chinese man with graying hair, wearing a casual dark puffer jacket, exaggerated anxious expression with raised eyebrows and open mouth as if complaining, plain warm indoor background, wide 16:9 composition, no text, no watermark`
- **空镜（标题卡用）**：`Photorealistic wide shot of a Chinese law office interior, wooden desk with a small nameplate, tall bookshelves full of law books, two empty chairs facing the desk, warm cinematic lighting, no people, wide 16:9 composition, no text, no watermark`

一致性要点：多集沿用**同一套英文人物描述**（只改剧本不改长相）；如需微调，用返回的 `snapshot_id` 做 `resume_from_snapshot_id` 续画。

## 2. 中文双人配音（逐句合成）

```bash
/opt/hatch/bin/tts speak --language zh --voice <VOICE_ID> \
  --output audio/line01.mp3 --text-stdin <<< "台词文本"
```

- 律师（沉稳）: `avocado_v2:vd2_exacting_pillar`
- 咨询者（欢快）: `avocado_v2:vd2_r82_rep5k_0686_v068_28k_g5k`
- 必须 `--language zh`；文本走 stdin 传，避免 shell 引号问题。
- **逐句合成**（不要整段一次合成）：逐句才能拿到每句时长做画面卡点。
- 合成后记录每句时长：`ffprobe -v error -show_entries format=duration -of csv=p=0 line01.mp3`
- 剧本存为 TSV：`speaker<TAB>voice<TAB>text` 三列（如 `~/workspace/douyin-remake/script.tsv`）。

## 3. ffmpeg 合成

### 3.1 对白分段（每句一段，画面按说话人轮切 + 轻微推进）

```bash
# DUR = 音频时长 + 0.45（留气口）；FRAMES = round(DUR*25)
# 注意：只渲染视频（-an），音频按"坑2"单独处理
ffmpeg -y -loop 1 -framerate 25 -i <说话人图片> \
  -vf "scale=1400:788,crop=w='1400-152*n/FRAMES':h='788-86*n/FRAMES':x='(in_w-out_w)/2':y='(in_h-out_h)/2',setsar=1" \
  -t DUR -an -c:v libx264 -preset veryfast -crf 20 seg01.mp4
```

动态幅度：crop 从 1400×788 收到 1248×702（约 12% 推进），奇偶段轮流推进/拉远，手机上肉眼可见；之前 5% 的版本用户反馈"像静止图"。

**坑1**：crop 里的帧计数变量是 `n`，不是 `on`（`on` 是 zoompan 的）。写错会报 `Undefined constant`，整段失败。

**坑2（致命）**：**永远不要用 `-c copy` 拼接 AAC 音频**。每段单独编码出的 AAC 直接 concat 会拼坏音轨——解码器报 `Invalid data found when processing input`，播放器放不出声音（2026-10-12 两集全部中招）。正确做法：分段只渲染视频（`-an`），音频单独用 concat demuxer 拼好后**只编码一次**成 AAC，最后再和视频封装：

```bash
# 音频轨单独拼（静音 bed + 各句 mp3 交替），只编码一次
ffmpeg -y -f concat -safe 0 -i alist.txt -c:a aac -b:a 128k -ar 44100 -ac 2 audio_full.m4a
# 视频轨单独拼（全段参数一致，-c:v copy 安全）
ffmpeg -y -f concat -safe 0 -i vlist.txt -c:v copy vraw.mp4
# 封装
ffmpeg -y -i vraw.mp4 -i audio_full.m4a -c:v copy -c:a copy -movflags +faststart -shortest muxed.mp4
```

成品必须全量解码验音频：`ffmpeg -v error -i final.mp4 -map 0:a -f null -`，出现 `Error` 即不合格。

### 3.2 标题卡（2.8s，空镜 + 静音轨，保证 concat 不报错）

```bash
ffmpeg -y -loop 1 -framerate 25 -i office.png \
  -f lavfi -i "anullsrc=r=44100:cl=stereo:d=2.8" \
  -vf "scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,setsar=1" \
  -t 2.8 -c:v libx264 -preset veryfast -crf 20 -c:a aac seg00_title.mp4
```

### 3.3 拼接（视频轨；音频见"坑2"单独处理）

```bash
printf "file 'v00_title.mp4'\nfile 'v01.mp4'\n..." > vlist.txt
ffmpeg -y -f concat -safe 0 -i vlist.txt -c:v copy vraw.mp4
```

视频全段编码参数一致，`-c:v copy` 拼接安全；音频绝不用 `-c copy` 拼。

### 3.4 压字幕 + 水印（一次过，用 filter script 文件避开引号地狱）

字体：`/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc`（**坑2**：此环境 drawtext 不支持 `fontindex` 参数，直接写 `fontfile='...ttc'` 即可，不要加）。

overlays.txt 内容示例（每行一个 drawtext，逗号分隔）：

```
drawtext=fontfile='/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc':text='AI制作 · 纯属虚构 · 仅供娱乐':fontsize=26:fontcolor=white:borderw=2:bordercolor=black:x=28:y=22:enable='between(t,2.8,108.4)',
drawtext=fontfile='...':text='我是律师不是法师':fontsize=84:fontcolor=white:borderw=3:bordercolor=black:x=(w-text_w)/2:y=(h-text_h)/2-60:enable='between(t,0,2.8)',
drawtext=fontfile='...':textfile='seg01_sub.txt':fontsize=46:fontcolor=white:borderw=3:bordercolor=black:x=(w-text_w)/2:y=h-text_h-56:line_spacing=8:enable='between(t,3.10,7.36)'
```

- 字幕：白字 + 3px 黑边，底部居中，距底 56px；长句用程序按 15 字/行折行后写进 textfile。
- 标题卡三行：主标题 84px / 副标题"（复刻版）"44px 金色 / 底部小字"本片为AI生成复刻演示·人物配音均为合成"24px。
- 顶部水印从标题卡结束放到片尾，全程 constant。

```bash
ffmpeg -y -i raw.mp4 -filter_script:v overlays.txt \
  -c:v libx264 -preset medium -crf 19 -c:a copy final.mp4
```

## 4. 质检（抽帧必查）

- 标题卡：三行字无缺字、不断行错位。
- 任抽 2 句对白帧：字幕 ≤3 行、与配音逐字一致、说话人与画面人物一致。
- 片尾：音频视频同时结束，无黑场拖尾（`ffprobe` 看 duration）。
