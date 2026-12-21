# SOURCE — local-muse-animated-short-film

- 上游仓库：https://github.com/sonlovinbot-team/Muse-animated-short-film
- 上游作者：Đặng Hữu Sơn (sonlovinbot)
- 许可证：MIT（见 LICENSE，Copyright (c) 2026 Đặng Hữu Sơn (sonlovinbot)）
- 克隆 HEAD：72561de52eb8e9ee240f5f79d0485e8d584912a8
- 安装日期：2026-11-22
- 安装方式：只做 `git clone` 到 /tmp 再复制文件到本目录，未运行任何上游安装脚本、未执行远程代码；已排除 `.git`。未用到备用地址 sonlovinbot/Muse-animated-short-film。
- 改动：SKILL.md 原文未改；仅改安装路径（按本地惯例装到 Muse 的 `~/workspace/custom-skills/`）。原文为越南语，未翻译。
- 内容：动画短片全流程（角色表 → 剧本圣经 → 关键帧 → mega prompt → 视频 → 旁白 → ffmpeg 成片），样片《The Last Lantern》流程完整。
  - `SKILL.md`、`README.md`
  - `references/01-character-sheets.md`、`02-story-and-script.md`、`03-keyframes.md`、`04-mega-prompts.md`、`05-video-generation.md`、`06-vo-production.md`、`07-assembly.md`、`08-lessons.md`
  - `examples/the-last-lantern/`：`FLOW.md`、`MEGA_PROMPTS.md`、`README.md`、`STORY.md`、`VO_SCRIPT.md`
  - `docs/`：流程图与角色/关键帧示例图
  - `.github/scripts/expire_ads.py` 为上游 CI 脚本（定时清理 README 广告块），本 Skill 使用中不运行、不依赖
- 两条硬规矩（上游原文）：全项目画幅锁定（16:9 或 9:16 二选一，全部参考图同画幅）；上一景末帧 = 下一景首帧的 match-cut。每景约 10 秒，景数 =  ceil(总时长 ÷ 10)。
