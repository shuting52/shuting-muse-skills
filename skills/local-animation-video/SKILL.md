---
name: local-animation-video
description: "用 Muse 做动画视频：Remotion / Motion Canvas / Manim 出成片，Motion / Anime.js / Shifty / TweenJS 做动效，Two.js / Konva / Lottie 做 2D，Three.js / Babylon.js / LUME 做 3D，Proton 做粒子，gifenc 出 GIF，Blender / Godot 做重型 3D 与游戏动画。触发语：动画视频、做动画、Remotion、Motion Canvas、Manim、做个动画视频。"
---

# 动画视频（18 个工具已装）

工具箱在 `~/workspace/animation-tools/`，对照表与装法见那里的 `README.md`。
先按任务选一条主线，不要 18 个全用：

- **一句话出成片 MP4**：Remotion。先读 `repos/skills/skills/remotion-best-practices/SKILL.md`，再读要用的子技能（create / markup / studio / render），按官方写法建 composition，`npx remotion render` 出片。Remotion 免费额度：个人、≤3 人公司、非营利、评估免费。
- **图解/科普动画**：Motion Canvas（`@motion-canvas/core` + `@motion-canvas/2d`），TypeScript 写 scene，实时预览，ffmpeg 导出。
- **数学公式/图形**：Manim，`~/workspace/animation-tools/venv/bin/manim render -qm -p`，渲染靠 ffmpeg + cairo/pango（本机已有）。
- **网页动效**：Motion（原 Framer Motion）、Anime.js（时间轴/错峰）、Shifty（缓动引擎）、TweenJS（顺序补间）、Ola（数值平滑）。
- **2D 矢量/交互**：Two.js、Konva（可交互画布）、Lottie Web（播 AE 导出的 Lottie JSON）。
- **3D**：Three.js、Babylon.js（`@babylonjs/core`）、LUME（HTML 标签写 3D，`lume` 包）。
- **粒子**：Proton（npm 包名 `proton-js`）。
- **GIF**：gifenc。
- **重型**：Blender 在 `bin/blender/`、Godot 在 `bin/godot`，都是官方 Linux 二进制，不是从 1.4–1.9GB 源码编译的。

## 铁律

- 先出一个能跑通的小样再扩：Remotion 先 render 3 秒，Manim 先 render 一个 Scene，网页动效先在浏览器里看一帧。
- 导出成品放 `~/workspace/animation-tools/output/`，文件名带日期和尺寸。
- 改动只动用户点名的那一处；参考图/参考视频只作参考，不擅自打包进安装包。
- 数字、时长、帧率以实测为准，不编：render 出来用 ffprobe 验过再报。
