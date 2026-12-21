# 生产管线

以下全部参数均为实测跑通值，照抄即可。成片规格：1080×1920 竖屏，25fps。

## 1. AI 生图（9:16 竖屏）

用 `media.generate_image`，每张单独一次调用。提示词模板（替换与场景）：

- **产品场景图**：`Photorealistic product photography of on a bright modern kitchen countertop, morning sunlight from window, fresh fruits beside it, condensation drops on cup, appetizing commercial style, vertical 9:16 composition, no text, no watermark`
- **AI 模特手持**：`Photorealistic lifestyle photo of a young Chinese woman's hand holding pouring fresh orange juice into a glass, bright kitchen background softly blurred, natural daylight, vertical 9:16 composition, no text, no watermark`
- **前后对比图**：`Split-screen comparison photo, left side: messy kitchen counter with dirty dishes, right side: clean counter with, bright and tidy, vertical 9:16 composition, no text, no watermark`
- **图文式配图**：产品白底图 + 大字标题区留白（上 1/3 留空给标题文字）。

一致性：同一产品沿用同一套英文产品描述；多图用返回的 `snapshot_id` 做 `resume_from_snapshot_id` 续画保一致。

## 2. 实拍清单（有条件必拍，信任感来源）
- 开箱：俯拍，手入画拆包装
- 细节特写：充电口/刀头/材质，微距慢推
- 使用演示：第一视角实操，一镜到底不剪断（防"假演示"质疑）
- 对比测试：分屏/前后对比，同一机位同一光线

## 3. 中文带货配音（逐句合成）

```bash
/opt/hatch/bin/tts speak --language zh --voice <VOICE_ID> \
--output audio/s01.mp3 --text-stdin <<< "口播文本"
```

- 欢快声 `avocado_v2:vd2_r82_rep5k_0686_v068_28k_g5k`（已验证，适合好物种草）
- 沉稳声 `avocado_v2:vd2_exacting_pillar`（已验证，适合 3C/高客单价）
- 必须 `--language zh`；文本走 stdin 传，避免 shell 引号问题。
- **逐句合成**（不要整段一次合成）：逐句才能拿到每句时长做画面卡点。
- 合成后记录每句时长：`ffprobe -v error -show_entries format=duration -of csv=p=0 s01.mp3`
- 节奏：带货口播偏快，靠短句+标点停顿（，。）控制；**价格数字前后加停顿**，放慢加重。
- 剧本存为 MD：分段/口播/画面/时长四列（见 `script-formula.md` 示例表）。

## 4. ffmpeg 合成（9:16）

### 4.1 分段（每段=一个卖点，画面轻微推进）

```bash
# DUR = 音频时长 + 0.4（留气口）；FRAMES = round(DUR*25)
# 只渲染视频（-an），音频按"坑"单独处理
ffmpeg -y -loop 1 -framerate 25 -i seg_img.png \
-vf "scale=1215:2160,crop=w='1215-135*n/FRAMES':h='2160-240*n/FRAMES':x='(in_w-out_w)/2':y='(in_h-out_h)/2',setsar=1" \
-t DUR -an -c:v libx264 -preset veryfast -crf 20 seg01.mp4
```

推进幅度约 11%，奇偶段轮流推进/拉远。**坑**：crop 里的帧计数变量是 `n` 不是 `on`；**永远不要用 `-c copy` 拼接 AAC 音频**——分段只渲染视频，音频用 concat demuxer 拼好后**只编码一次**：

```bash
ffmpeg -y -f concat -safe 0 -i alist.txt -c:a aac -b:a 128k -ar 44100 -ac 2 audio_full.m4a
ffmpeg -y -f concat -safe 0 -i vlist.txt -c:v copy vraw.mp4
ffmpeg -y -i vraw.mp4 -i audio_full.m4a -c:v copy -c:a copy -movflags +faststart -shortest muxed.mp4
```

成品必须全量解码验音频：`ffmpeg -v error -i final.mp4 -map 0:a -f null -`，出现 `Error` 即不合格。

### 4.2 字幕 + AI 标识（filter script 文件避开引号地狱）

字体：`/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc`（此环境 drawtext 不支持 `fontindex` 参数，不要加）。

- 大字幕：白字 + 3px 黑边，fontsize=64，底部居中 `y=h-text_h-140`，每屏≤2 行（按 12 字/行折行后写 textfile）。
- 关键词高亮：单独 drawtext，`fontcolor=#FFD60A` 亮黄，同字号，盖在对应时间段。
- AI 标识：左上角小字"AI 生成"全程 constant（平台要求 AI 生成内容显著标识）。
- 价格数字：单独放大一档（fontsize=84）+ 黄色，加重锚点。

```bash
ffmpeg -y -i muxed.mp4 -filter_script:v overlays.txt \
-c:v libx264 -preset medium -crf 19 -c:a copy final.mp4
```

### 4.3 封面帧
`ffmpeg -ss 1 -i final.mp4 -frames:v 1 cover_raw.png`（再按 `publish.md` §1 加大字标题）。

### 4.4 BGM 说明
本地版**只留人声**不混 BGM；BGM 在抖音发布页用站内"热门配乐"添加（可吃一波流量）。如需本地预览版，配乐音量压到人声的 20% 以下。

## 5. 质检（抽帧必查）
- 任抽 2 个卖点帧：字幕≤2 行、与配音逐字一致、画面在演示该卖点
- 价格帧：数字与口播一致，无多一个零
- AI 标识全程在左上角；片尾 CTA 帧定格≥1.5 秒
- `ffprobe` 确认音视频同时结束，无黑场拖尾
