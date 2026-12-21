# 来源与同步说明

- 上游仓库：https://github.com/kaomei/stickman-video-director
- 安装内容：仅仓库内 `skills/directing-stickman-videos/` 一个 Skill 目录的完整拷贝（SKILL.md、references、scripts、assets、examples、tests），未拷贝仓库根目录的 README 展示素材（整库约 188MB，本 Skill 约 20MB）。
- 安装日期：2026-11-05
- 上游 HEAD（安装时）：eb4bb378c4716a617f9ad7d98a60379b9d1fa54a
- 本地路径：`~/workspace/custom-skills/local-stickman-video-director/`
- 后续上游更新时，需重新按此方式同步该目录，不能只凭旧文件断言已是最新。

## 运行时说明（2026-11-05 已装好并验过）

- 导演模式（A1–A5 / A6）是提示词与分镜工作流，装好即可用，无需额外依赖。
- Autopilot 本地渲染器在 `package.json` 中要求 Node >= 20，依赖 `@napi-rs/canvas`：2026-11-05 已在该目录跑 `npm ci` 装好（node_modules 约 33MB），本机 Node v24.22.1、FFmpeg/FFprobe 8.1.2 均满足要求；`node scripts/autopilot.mjs doctor` 五项全过（node / ffmpeg / ffprobe / canvas / fonts）；`npm test` 102 项全过、0 失败。
- 唯一缺项是 Gemini API Key（doctor 显示 `gemini_key_present: false`）：只影响可选的 Gemini 语音/图片适配器，本地渲染本身不需要；要用 Gemini 生成旁白或图片时再另行授权配置，Key 本身不存入本文件。
