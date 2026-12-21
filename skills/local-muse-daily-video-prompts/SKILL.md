---
name: muse-daily-video-prompts
description: 每天为 Muse 视频生成写一条不重复的中文提示词（跳舞、日常Vlog等），沿用“中文提示词（10.00秒）+人物/道具/场景/光线/机位/分镜/风格/音频/参数/负面提示词”结构，并记录历史防止重复。用户要 Muse 视频提示词、每日视频创意、出今日视频，或日常 routine 触发时使用。
---

# Muse 每日视频提示词（全自动）

本 skill 只负责写提示词。视频由用户自己在 Muse 里生成，本 skill 不调用任何付费 API，只用免费方法：读写本地文件，用 shell/python 做随机和查重。

触发语：出今日视频、每日视频、Muse 视频提示词、今日视频创意、muse-daily-video-prompts。

## 文件（安装后路径，以本机为准）

- Skill 目录：`~/workspace/custom-skills/local-muse-daily-video-prompts/`
- 历史库：`~/workspace/custom-skills/local-muse-daily-video-prompts/history.jsonl`。每行一条 JSON：`{"date","title","category","theme","outfit","scene","camera","mood","music","duration","file"}`。
- 选题池：`~/workspace/custom-skills/local-muse-daily-video-prompts/themes.json`
- 离线选题脚本：`~/workspace/custom-skills/local-muse-daily-video-prompts/scripts/daily_runner.py`
- 系统指令原文：`references/SYSTEM_PROMPT.md`（可整段粘贴到 Muse 的自定义指令/项目指令）
- 空白模板：`references/PROMPT_TEMPLATE.md`
- 完整示例：`references/today-example.md`（海边栈桥·日落散步 Vlog，2026-11-01）
- 原始说明：`references/SKILL_reference-original.md`、`README.md`
- 每日输出：`~/workspace/muse-daily/YYYY-MM-DD.md`
- 用户回传的 Muse 成片（可选）：`~/workspace/muse-daily/media/YYYY-MM-DD_n.mp4`。保存后把路径写回当天那条历史记录的 `media` 字段。
- 参考风格样例（有就读，读不到也能照常执行）：`/workspace/omni-scraper/out/beizhi606-prompts/prompts.md`

注意：原包里的 `/workspace/muse-daily/` 在本机对应 `~/workspace/muse-daily/`，历史与选题池的唯一正本在 Skill 目录内，不要另建一份 history 造成两套记录。

## 每日流程

1. **读历史。** 读取 history.jsonl，取最近 60 条的 category/theme/outfit/scene/camera/mood。
2. **选主题。** 用当天日期（Asia/Shanghai）做随机种子，从下面的维度池里各抽一项，规则如下：
- 和最近 14 天任意一条的 (theme, scene) 组合重复，就重抽。
- outfit、scene 在最近 7 天内出现过，就重抽。
- category 不能连续 3 天相同，跳舞和 Vlog 大致对半轮换。
- 池子用完时，自行新增同级的新选项，并写进历史。
3. **写提示词。** 按下方模板写完整的 Muse 提示词。分镜时间必须首尾相接、总和等于时长，切镜点要写进“音频”一节。
4. **自检。** 逐项确认：
- 各节齐全；
- 分镜覆盖 0 到总时长；
- 人物一节含一致性语句；
- 与历史不重复；
- 负面提示词针对本条的道具和动作写了。
5. **保存。** 写当天的 md 文件，并往 history.jsonl 追加一行。
6. **输出给用户。** 按“输出格式”给出；默认 1 条，用户要求时给 N 条，N 条之间互相也不能重复。

离线选题快捷方式（只出设定骨架，细节再按 SYSTEM_PROMPT 扩写）：

```bash
python3 ~/workspace/custom-skills/local-muse-daily-video-prompts/scripts/daily_runner.py # 今天的设定
python3 ~/workspace/custom-skills/local-muse-daily-video-prompts/scripts/daily_runner.py --save # 同时写入 history.jsonl
python3 ~/workspace/custom-skills/local-muse-daily-video-prompts/scripts/daily_runner.py 2026-11-02 # 指定日期
```

`--save` 会真实追加历史，没确认不要带 `--save` 跑，避免把一次试跑写进防重复记录。

## 维度池（示例，可扩充）

- **category / 标签**：跳舞、日常Vlog、穿搭展示、旅行Vlog、运动、才艺表演、氛围写真短片
- **跳舞主题**：韩系女团卡点、街舞 Popping、爵士舞 Jazz、中国古典舞水袖、拉丁恰恰、甩发 Wave、手势舞、K-pop 副歌 killing part、芭蕾足尖小段、西部牛仔步、Locking、泰式传统舞手势、Breaking地板动作、旗袍复古舞
- **Vlog 主题**：早晨咖啡店、周末逛市集、海边日落散步、雨天便利店、健身房打卡、做早餐、地铁通勤、花店买花、夜市小吃、露营搭帐篷、书店翻书、骑行江边、宠物店撸猫、温泉旅馆、机场出发、烘焙蛋糕
- **场景**：天台霓虹、练习室镜墙、街头涂鸦墙、樱花小路、海边栈桥、复古港风街、白色极简影棚、沙漠公路、雪地木屋、古镇石板路、游乐园旋转木马、地下停车场、傍晚户外营地、竹林小径、城市天桥、麦田
- **服装**：牛仔套装、白衬衫百褶裙、运动背心+工装裤、改良旗袍、针织开衫+长裙、皮衣短靴、碎花连衣裙、JK制服、汉服、亮片舞台装、oversize卫衣、网球裙套装、西装短裤套装、吊带长裙+草帽
- **机位语言**：
- 跳舞：低机位仰拍广角、环绕跟拍、固定全景卡点推拉、甩镜转场、俯拍旋转、一镜到底跟拍。
- Vlog：第一人称手持、前置自拍、侧跟、一镜到底、固定三脚架+手持穿插。
- **光线**：傍晚逆光、清晨柔光、阴天散射、夜晚霓虹、室内暖灯、正午硬光、蓝调时刻
- **情绪**：甜酷、元气、松弛、慵懒、飒、治愈、复古、清冷

## 提示词模板（照这个结构写，内容换成当天主题）

```
完美muse做的

中文提示词（10.00秒）
人物

• 脸部：完全按（或 @Image1），五官、脸型、发型、发色都以大头照为准，每个镜头保持同一张脸。<发型与动态描述>
• 服装和身材：完全按（或 @Image2），包括服装款式、颜色、配饰、鞋子和身材比例。没有参考时备用：
• <服装逐条>
• 一致性：N 个镜头里人物的脸和服装都不能变。

道具
• <逐条>

场景
• <地面/左右/背景/天空逐条>

光线：<时间、光向、色调、暗角>

机位：<高度、焦段、畸变、运镜>

分镜
镜头1｜0.00–X.XX秒｜<一句话>
• 机位：…
• 0.00–0.30：…
…（每镜 2–4 个时间段，直到总时长；可以有“转场｜a–b秒”）

风格：<写实真人质感、类型、色调…>

音频：保留背景音乐，切镜点 a、b、c 秒都对准音乐节拍，<关键动作>卡在重拍上。（Vlog 可写环境音+轻音乐，口播时写音色）

参数：10.00 秒，16:9 横屏（Vlog/自拍可用 9:16 竖屏），1920×1080，30fps 或 60fps 都可以。

负面提示词：换脸、五官变形、发型改变、服装颜色或款式变化、多出手指、手部畸形、肢体扭曲、腿部比例异常、<本条道具/动作专属项>、画面闪烁、过曝、文字水印、背景变形。
```

写作要求：
- 句子要口语、具体，写清方向（画面左/右）、身体动作、头发和布料随风的动态。
- 跳舞条目每 0.3–0.7 秒写一个动作节点；Vlog 条目镜头少、每镜更长，多写生活细节和手持晃动。
- 用户给了参考图时，用 @Image1（大头照）、@Image2（三视图/全身）绑定；没给就用的说法，并给出备用穿搭。
- 时长默认 10.00 秒；Vlog 可以写 8–15 秒。Muse 提示词过严会生成失败，提醒用户可以拆段生成，或简化服装描述后重试。

## 输出格式

```
📅 YYYY-MM-DD｜<短标题，如“天台霓虹·韩系女团卡点”>
标签：#跳舞 #甜酷 #夜景
建议时长：10.00秒｜比例：16:9｜参考图：大头照 + 三视图
---
<完整 Muse 提示词，可直接复制>
---
已存档：~/workspace/muse-daily/YYYY-MM-DD.md
```

## Routine 用的指令（每天早上触发）

> 使用 muse-daily-video-prompts skill：读取 Skill 目录下的 history.jsonl，按今天日期（Asia/Shanghai）选一个近 14 天未用过的主题（跳舞和 Vlog 轮换），写 1 条完整的 Muse 中文提示词，自检后存档到 ~/workspace/muse-daily/ 并追加历史，然后把“输出格式”的内容发给我。不要调用付费 API。

## 安装来源与初始状态

- 来源：用户 2026-11-01 上传的 `~/workspace/user/files/muse-daily-muse-pack_3_bpvg.zip`（15KB，8 个文件）。
- 初始 history.jsonl 已有 2 条，均为 2026-11-01：西部营地·牛仔甩鞭（跳舞）、海边栈桥·日落散步 Vlog（日常Vlog），属包内自带种子，未经本机试跑追加。
- 安装时仅改了路径指向（Skill 目录内找 themes/history，脚本放在 scripts/），未改选题池、防重复规则和提示词结构；daily_runner.py 已通过语法检查与 2026-11-01 试跑。
