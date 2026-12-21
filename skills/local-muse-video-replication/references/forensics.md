# 取证：机器量硬数

先跑脚本，再看图。脚本在 `../scripts/forensics.sh`，用法：

```bash
bash scripts/forensics.sh source.mp4 out/
```

脚本产出：

- `probe.txt`：ffprobe 的宽、高、帧率、精确时长
- `first_frame_clean.png`：第 0 秒首帧，纯英文名
- `contact_sheet.jpg`：每秒 2 帧、4x3 拼图
- `grid_first.png` / `grid_mid.png`：叠加 10% 网格的关键帧
- `audio_16k.wav`：16k 单声道音轨

手动等价命令，逐条核对过：

```bash
# 1. 查清真实分辨率、帧率和精确时长
ffprobe -v error -select_streams v:0 \
  -show_entries stream=width,height,r_frame_rate \
  -show_entries format=duration -of default=nw=1 source.mp4

# 2. 导出纯英文名首帧（防 Muse 上传 400 报错）和每秒 2 帧的 4x3 抽帧拼图
ffmpeg -y -v error -ss 0.0 -i source.mp4 -frames:v 1 first_frame_clean.png
ffmpeg -y -v error -i source.mp4 -vf "fps=2,scale=360:-1,tile=4x3" -frames:v 1 contact_sheet.jpg

# 3. 单独导出 16k 单声道 WAV 音轨，方便核对真实原声和卡点
ffmpeg -y -v error -i source.mp4 -vn -ac 1 -ar 16000 audio_16k.wav

# 4. 10% 网格关键帧（第 0 秒示例，中间帧把 -ss 换成对应秒数）
ffmpeg -y -v error -ss 0.0 -i source.mp4 -vf "drawgrid=w=iw/10:h=ih/10:t=2:c=white@0.6" -frames:v 1 grid_first.png
```

## 读什么

- 画幅：原片常见 1080x1920、9:16。Muse 原生只出 720p / 24fps，写词时按这个预期评估，不要催 4K 60fps。
- 精确秒数：写到小数点后两位，例如 6.00 秒、11.08 秒、15.08 秒。超过 10.0 秒必须分段。
- 一镜到底还是多镜：有切点优先在切点分段；单镜长片均分。
- 音轨：测 BPM 和强拍峰值。例如 V10 是 120 BPM，每 0.50 秒一拍，第 2.00 秒和第 4.00 秒各有一个 +9.9 dB 强拍，正好对上两次点击变装。
- 首帧检查：黑屏、眨眼、运动糊、水印、贴纸、硬字幕、上下黑边，逐项打勾。分段首帧尤其要肉眼看一眼。

## 首帧两个暗坑

1. 原片干扰：画面右上角全程贴绿色马赛克贴纸，尾帧右上角还藏平台水印。直接传原帧，模型会把绿马赛克画进整条成片。处理：先写干净无水印的生图词，在 Muse Image 或 Nano Banana Pro 重出一张白墙首帧，再进图生视频。
2. 分段截帧撞眨眼：按中点均分截在 5.50 秒，刚好撞上眨眼瞬间，截出半闭眼翻白眼的废帧。往前挪 0.07 秒到 5.43 秒，眼神立刻清澈睁开。脚本再自动，每段首帧也要肉眼确认没黑屏、没眨眼、没运动糊再进 Muse。

## 下载来源

- X / YouTube 等公开平台：本机装 yt-dlp，直接拉最高清 MP4。
- 抖音站内链接：网页端校验新鲜 Cookie 和风控，yt-dlp 命令行直拉会被拦。最省时间的办法是手机或电脑直接把视频存成 MP4，跳过下载，直接跑本地拆解。

## 增补（2026-12-14 对照教程核对）

- 自动切镜检测（脚本未内置，手动跑）：`ffmpeg -i source.mp4 -filter:v "select='gt(scene,0.4)',showinfo" -f null - 2>&1 | grep showinfo`，读 pts_time 即切点秒数；阈值 0.4 漏检快切时降到 0.3。切点决定超 10 秒在哪分段、是一镜到底还是多镜。
- BPM 与强拍峰值（脚本未内置）：教程 V10 例是工具测出 120 BPM、每 0.50 秒一拍、2.00/4.00 秒 +9.9 dB 峰值对上点击变装。本地无自动 BPM 工具时：听 `audio_16k.wav` 数拍（拍间隔秒数取倒数 ×60），或看波形峰值时间戳对画面动作；写进提示词的 BPM 必须有实测依据，不许猜。装了 librosa 的环境可用 `librosa.beat.beat_track`，但不为此新装依赖。
- 接触表时间戳：脚本 tile 拼图不带时间戳，每格间隔 = 0.5 秒（fps=2），按格序推算；要带时间戳的版本加 `drawtext` 需字体文件，未内置，读图时在记录里标注格序对应秒数。
- 网格帧：脚本只出首帧与中间帧两张 10% 网格；教程要求开场/中段/结尾坐标对照，结尾帧手动补：把命令里 `-ss` 换成 `时长-0.1` 再跑一张 `grid_end.png`。
