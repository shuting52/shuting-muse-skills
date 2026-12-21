---
name: eric-100-skill-catalog
description: "Eric教程100个Skill分类目录与10套中文模板速查：视频创作、写作去AI味、增长营销、SEO、商业、设计、效率、职场、生活财务9大场景。触发语：100个Skill、Skill目录、深度比价、去AI味改写、UGC短片、每周复盘、清理收件箱、定制简历、诊断落地页、SEO体检、整理会议、摸底。只查目录不全装，常驻挑5-10条。"
---

# Eric 100 Skill 目录（本地速查，不全装）

来源：`~/workspace/eric-8/txt/6.txt`（外部教程，2026-12-14 用户授权落地）。本技能是目录+模板，不是把 100 个上游技能逐个装进来。

## 文件
- `catalog.md`：9 大场景 100 条（编号/英文名/一句话用途），已核 9 类 100 条。
- `templates.md`：10 套模板（触发词/步骤/输出/红线）+ 万能压缩指令，已核 11 节。

## 用法
1. 先查 catalog.md 定位编号，再看本地是否已有对应技能（下表），有就用已有的，不重复装。
2. 用模板时按 templates.md 对应节执行；缺关键参数停下来问，不猜。
3. 新的外部 SKILL.md 先用 templates.md 的万能压缩指令压成 200–380 字四块卡（触发词/硬流程/输出格式/红线），审查域名、登录/Cookie/Key、上传、删文件、任意命令后再决定装不装。
4. 常驻规则控制在 5–10 条；低频任务临时用，不塞长期记忆。

## 本地已装对应（去重，2026-12-14 核）
- 01 muse-video-prompt → `local-muse-video-prompt-skill`（含 bin/extract_frames.py，实测抽帧通过）
- 03 muse-video-skill → `local-muse-video-skill`
- 19 去AI味 → `local-loomi-wikipedia-deai-humanizer` + templates.md 第2套中文版（avoid-ai-writing 英文原版 40KB 未装，见 report-67）
- 21/22/29–50 等营销/SEO 多数 → `local-loomi-marketing-growth-skills/skills/`（coreyhaines31/marketingskills 本地副本，含 copywriting/copy-editing/cro/pricing/seo-audit/ai-seo 等）
- 设计类 63–72 → 本地 clay-design / liquid-glass / loomi 设计类多套，先查 skill_search
- 文档类 → 系统 documents 技能（PDF/DOCX/XLSX/PPTX），不重复装 anthropics 文档技能

## 红线
- 不自动下单、发邮件、发帖、付款；未经用户明确批准严禁执行。
- 不把登录 Cookie、Key、密码粘进对话或文件；要 Key/付费/登录的外部技能先停下记录。
- 不跑上游安装脚本；只克隆只复制文件并先审查。
