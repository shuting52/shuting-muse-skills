# SOURCE — local-muse-video-skill

- 上游仓库：https://github.com/LuoJiangYong/muse-video-skill
- 上游作者：Jiang Yong Luo（SKILL.md 署名 author: Hermes Agent + 钱多多）
- 许可证：MIT（见 LICENSE，Copyright (c) 2026 Jiang Yong Luo）
- 克隆 HEAD：e01a6cf04dbcd2b8adf18194c46a2cc55b522086
- 上游版本：0.36.7（SKILL.md 标注）
- 安装日期：2026-11-22
- 安装方式：只做 `git clone` 到 /tmp 再复制文件到本目录，未运行任何上游安装脚本、未执行远程代码；已排除 `.git`。
- 改动：SKILL.md 原文未改；仅改安装路径（按本地惯例装到 Muse 的 `~/workspace/custom-skills/`）。
- 内容：虚拟剧组前期策划引擎，只出剧本/分镜/美术/提示词包（Creative Pack），不做实际渲染。
  - `SKILL.md`、`CONSTITUTION.md`、`README.md`、`README.en.md`
  - `references/roles/`：导演/编剧/摄影/美术/特效/声音 6 个角色文件
  - `references/cases/`：38 个案例技法库（INDEX.md 注明案例总数 38，含 APPLE-1984、BR2049、CHANEL-NO5-FILM、IKEA-LAMP 等）
  - `references/pipelines/default.md`（8 阶段 + 1 预留）、`fast-track.md`
  - `scripts/`：9 个确定性本地脚本（`prompt_assembler.py`、`build_index.py`、`export_html.py`、`export_xlsx.py`、`format_script.py`、`inventory.py`、`moodboard_compare.py`、`storyboard_grid.py`、`validate_state.py`，只做本地文件读写，无网络、无 eval；安装时仅做 `py_compile` 语法检查，未运行）
  - `assets/examples/`（sci-fi-short、studio-ad-full 两个完整示例）、`assets/templates/`、`assets/schemas/project-state.json`
  - `docs/preview/`：广东拖鞋等预览素材
- 关键边界（上游 SKILL.md 原文）：定位是产出 Creative Package，由用户导入下游工具制作；不做实际视频渲染、AI 生图/生视频。
