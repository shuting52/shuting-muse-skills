# SOURCE — local-muse-video-prompt-skill

- 上游仓库：https://github.com/masonmosen/muse-video-prompt-skill
- 上游作者：Mason Mosen
- 许可证：MIT（见 LICENSE，Copyright (c) 2026 Mason Mosen）
- 克隆 HEAD：e184502501b0c2599117d5b6d1540797922c9792
- 安装日期：2026-11-22，2026-12-16 更新到上游 e184502（只复制 README.md、SKILL.md，本地案例文件保留）
- 安装方式：只做 `git clone` 到 /tmp 再复制文件到本目录，未运行任何上游安装脚本、未执行远程代码；已排除 `.git`。
- 改动：SKILL.md 原文未改；仅改安装路径（上游默认装到 Claude Code 的 `~/.claude/skills/`，此处按本地惯例装到 Muse 的 `~/workspace/custom-skills/`）。
- 内容：六段式电影提示词 → 生成 → 多段拼接 → 抽帧验证的完整闭环。
  - `SKILL.md`、`CONSTITUTION.md`、`README.md`
  - `references/prompt-template.md`、`consistency.md`、`dialogue.md`、`integration.md`、`model-notes.md`、`stitch-workflow.md`
  - `references/cases/INDEX.md`、`cases-2026-10-05.md`
  - `bin/extract_frames.py`（本地确定性脚本：只调 ffprobe/ffmpeg 抽帧，无网络、无 eval；安装时仅做 `py_compile` 语法检查，未运行）
- 关键边界（上游 SKILL.md 原文）：不承诺锁脸；单段 10 秒硬上限，长片用上一段快照接续再 ffmpeg 拼接；每段抽帧自查；音频/口型必须交用户终验；用户定稿提示词不擅改。
