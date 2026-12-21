# 短剧导演手册 · 路由与权威细节

本文件是 `master-handbook.md` 的细节册：套装架构、唯一权威归属、强制读取清单、按需触发台账、指令与子技能路由、共享契约。锁、预算、交付与工业法则在主手册；机检门与子码在 `master-handbook-checks.md`。入口与最新硬门以 `../SKILL.md` 为准，本册与之冲突时以 `../SKILL.md` 为准。

## 套装架构（1 总控 + 10 子技能 · 四层纵深）

用户只跟总控对话一次，路由由总控自动完成；用户明确点名某子技能时才直入该模块。子技能是内部专业分工，不要求用户手动切换，但总控不得跳过子技能：其固定模板与执行序列是硬规则，每阶段必须显式读取对应文件再写产物，禁止凭总控摘要代言（教训：FJ-1983 资产层只挂「九宫格」名字，模板 6 个结构化字段一个没产出）。

| 层 | 技能 | 职责 |
|---|---|---|
| L0 | `short-drama-director` | 总控：锁系统 / 素材形态 / 规则库 / 七段式 / 机检门位 / P0~P2 门禁；内含调度环 `blocking-direction.md`（P3 第一环） |
| L1 | `sd-decision-engine` | 情境映射 E01~E15 + 80/15/5 权重 + 情绪锚点表 + 构图雷区 A/B 双态白名单 |
| L2 | `sd-recon-engine` | 素材采风（〇·1 锁 ③④）：信源分级 + 采风四步 + 对标情报卡十三项 + 证据纪律 |
| L2 | `sd-script-engine` | 剧本：六阶段链 + 反捧杀 + 创作笔记 + 五视角审稿 + 会诊警报 + 台词七维 + 节奏矩阵 + 外来剧本润色层（只补不动 + 回签） |
| L2 | `sd-asset-engine` | 资产：三清单 + 场景五宫格/立绘/道具 + 场景连续性 + 道具单实例锁 + 人群调度 |
| L2 | `sd-storyboard-engine` | 文戏分镜：机位 + 段内衔接 5 维 + 运镜 5 模式 + 故事板图 + SHOT_TEXT 卡 + 剧情分镜格 + P4.5 预演故事板 |
| L2 | `sd-combat-engine` | 通用打戏（R2）：八类自然句 + 铁律 + 招式库 + 摄影机行为锁 + 战场群战速查 |
| L2 | `sd-xuanhuan-engine` | 玄幻仙侠打戏（R3）：黄金颗粒度 + 双向力量互换 + 尺度四件套（独立仓库） |
| L2 | `sd-real-engine` | 真人写实打斗（R1）：11 环动力链 + 真实格斗招式库 + 多人战斗调度（独立仓库） |
| L3 | `sd-feed-engine` | 投喂适配：A/B/C 模式 + 投喂层闸门（独有七类）+ 素材映射/人物锚定 + 多段衔接 + 工程语言清洗 |
| L3 | `sd-qc-engine` | 质检：连续性台账 + 剪辑转场分段门 + 声音设计 + 后期音乐 + 机检手册 |

管线：〇·1 素材来源 → 决策（情境锚点）→ P1 剧本 → P2 资产 → 调度（站位/权力几何/节拍）→ P3 分镜 + 故事板图（打戏自动判档）→ P4 投喂封装 → P5 质检（一跑到底，见主手册三防）→ 看板 + P4.5 预演故事板。跨阶段共享权威（锁、七段式、画幅、段缝、FACS、规则库、机检脚本）留总控，领域规则下沉子技能。

本包文件：`SKILL.md` 入口；`references/` 规则库（含 `style-bible/` 画风锁 8 份）；`scripts/` 机检与生成脚本——`check_locks.py` 锁台账硬检、`audit_contract.py` 交付契约与权威源核销、`validate_prompt.py` 稿件机检、`check_asset_blocks.py` 资产段自检 A1~A6、`check_package.py` 包级自检、`sd_core.py` 公共解析内核 + project_state 台账、`slice_context.py` 阶段切片与报账、`compile_feed.py` 投喂装配、`build_board_lite.py` md 编译单文件 HTML 看板、`generate_emotion_curve.py` 情绪曲线、`project_bundle.py` 项目打包校验/导出、`style-lock-ladder.py` / `style-lock-recommend.py` 画风锁出卡。打包时脚本全跑 `--self-test`。

多平台适配：WorkBuddy 走 P0→P5 六阶段会话流转并挂对应台账（M0《外观档案册》/ M1《资产编号册 + 素材接线单》/ M2《资产图册》）与 2x2 顶视图；豆包智能体 / 扣子 (Coze) 输出结构化 JSON 并自动分块防截断；OpenClaw 原生 CLI 与 Tool-Call；Dify / 通用大模型单文件 Prompt 独立运行。

## 唯一权威归属（每域一个 SOURCE OF TRUTH，其余引用不重定义）

| 规则域 | 唯一权威 | 边界 |
|---|---|---|
| 素材来源（〇·1） | `sd-recon-engine/SKILL.md` + 其 references | 总控只管锁判定与挂载条件 |
| 锁系统（〇·1/A/B/C/D/I + 板式/站位方案） | `../SKILL.md` 〇节（最新） | 子技能引用不定义；主手册只作速查 |
| 模型版本契约与七段式 | `model-adapters.md` §5 | 主手册只做能力概览 |
| 画幅 | `aspect-ratio-adaptation.md` | 其余只写「按 B 锁执行」 |
| 段缝衔接（D ①②③） | `segment-splicing.md` | sd-feed / sd-storyboard 各留薄指针 |
| 技巧型转场（D ④） | `creative-transition-library.md` | 按剧情选用非必用 |
| 画外声 OS/VO | `vo-os-weaving.md` | — |
| 生产顺序 P0~P5 | `asset-first-pipeline.md` | 子技能只写自己阶段硬产出 |
| 剧本引擎与台词七维 | `sd-script-engine/` | 主手册只列法则名 |
| 资产（三清单/板式/道具/场景） | `sd-asset-engine/` + `asset-spatial-ledger.md` | 「图N」编号以 `asset-first-pipeline.md` 为准 |
| 文戏分镜与机位 | `sd-storyboard-engine/` | `camera-specs-15rules.md` 只保留规格 |
| 打戏三档 | R3→`sd-xuanhuan-engine` / R1→`sd-real-engine` / 通用→`sd-combat-engine` | 主手册只保留档位判定 |
| 投喂封装与投喂层闸门 | `sd-feed-engine/` | 七段式字段以 `model-adapters.md` §5 为准；闸门与 C 系分工表在 `feed-mode-and-gates.md` §二 |
| 连续性/剪辑转场/声音/后期音乐 | `sd-qc-engine/` | P0~P2 门禁以 `quality-gate-review.md` 为准 |
| 出稿机检 | `../scripts/validate_prompt.py` | 手册在 `sd-qc-engine/references/machine-check-manual.md` |
| 包级自检 | `../scripts/check_package.py` | 打包时跑 |
| 版本口径 | `../SKILL.md` frontmatter + `../README.md` | 全包一个版本串，正文不写死；沿革不参与 CURRENT 判定 |
| 场面调度与站位决策 | `blocking-direction.md` | 怎么写进提示词归 `asset-spatial-ledger.md` §三 + `model-adapters.md` §5.0；本域管怎么决定 |
| 故事板图 · SHOT_TEXT 卡 · 剧情分镜格 | `storyboard-sheet-template.md`（§十一 = SHOT_TEXT）/ `plot-deduction-grid.md` | 五宫格场景图归 sd-asset-engine；HTML 看板归 `storyboard-board-lite.md`；15 格 PREVIS 归 sd-combat-engine；P4.5 预演故事板归 `p45-previs-storyboard.md`；互不替代 |
| 场景空间事实与状态变体 | `asset-spatial-ledger.md` §四 | 坐标系 / SET_STATE / 空气介质 / 尺度参照 / 年代锚；玄幻战力尺度归 sd-xuanhuan-engine |
| 素材存在形态与接线单 | `asset-delivery-modes.md` | `asset-first-pipeline.md` 只写门禁速查；「图N」要素归 `asset-spatial-ledger.md`；引用红线归 `asset-mapping-and-rules.md` |
| 画风锁知识库（F 锁） | `style-bible/` 8 份 + 两个 style-lock 脚本 | 锁纪律见主手册 I 锁；11 槽位/成品块/判据引用不重定义；交付层零人名归本域 |
| 表演（行为与动机） | `acting-direction.md` | 面部微表情归 `facs-*` 三份；神态纪律归 `shot-economy-and-acting.md` §五·五 §六 |
| 台词语感 + 对白密度 | `sd-script-engine/references/dialogue-naturalization.md` | 诊断归 `dialogue-doctor-7d.md` + `roundtable-review.md` §1.12；量归 `dialogue-speed-check.md`；方言口音归外挂词典 |
| 交付层形态与踩坑 | `delivery-pitfalls.md` | 主手册 C·补 只写件数/分层/命名硬门；资产字段以 sd-asset-engine 三模板为上位权威 |
| 成片穿帮防治与复盘归因 | `blooper-prevention-playbook.md` | C35~C39 只在机检手册登记；画幅-剧型分档（§十·10.0）在此唯一权威：16:9 半精品要意境 vs 9:16 竖屏只要台词钩与冲突 |
| 群像行为调度 | `crowd-behavior-direction.md` | 三层闸门 + 停顿-恢复曲线 + 投喂三槽位；`GRP-N` 锁长相（资产）/ blocking 锁点位（调度）/ camera-system §六 锁景别（分镜）/ 本文件锁行为；C40 唯一权威在此，C25b 是其反面 |
| 文武分镜逻辑 | `wenxi-wuxi-storyboard-logic.md` | 文武三轨时钟、反派禁站桩、破障独立成镜、群像四步调度与动态运镜，P3/P4 必读 |

外挂参考（非规则域）：`dialect-voice-control-dictionary.md`（全国 50 套方言 AI 配音控制词典）不进本表、不设门禁、不参与机检，只服务对白语气位音质维，按需查表。

冲突裁决顺序：① 本表唯一权威 → ② `../SKILL.md` 锁系统 → ③ 子技能内文 → ④ 示例/演示产物。示例永不覆盖规则。

维护纪律：改规则或数值口径同步三处——本表对应行 + 唯一权威文件 + 机检脚本（涉及可机检项时），并在 `../CHANGELOG.md` 追加一条；三处不同步 = 变更不可见。

四条元规则：

1. **同概念单一权威**：同一概念出现 ≥2 处必须指定唯一权威，其余写指针（实证：`人物声音卡` 曾有三个互不覆盖的版本）。改动或新增时先问：这个概念还有几处写了？
2. **挂载即生效**：写了规则 ≠ 生效，决定生效的是它在不在必读清单或按需触发台账上。新增规则文件必须同步落一处挂载（必读清单 / 触发台账 / 子技能引用位），否则 `check_package.py` 打包即 FAIL。★ 标记只是重要声明，不保证被读到。
3. **禁令必须配供给**：边界加固型禁令（已有正向定义）可裸写；抽象目标型（只有「不许 X」没有「怎么做才对」）必须同时补方法/素材/示例/量化标准。判据：把禁令整句删掉，执行者还知道该怎么做吗？（实证：台词机械化、反派降智两次事故。）
4. **断言锁常量不锁字面数字**：计数类断言引用同一常量，旧值用显式防回归；把数字写死进断言等于给错值上锁，断言会反过来为错值背书。

## 强制读取清单（每阶段动手前显式读原文）

「自动路由」不会真的自动发生：文档被读到才生效。不显式读子技能文件 = 该层规则不存在。各阶段只列最小必读集（全量读物理上读不完，见主手册预算铁律），其余走下方触发台账现查；打戏段按档全量读本档核心库，不可切片，非打戏段不通读打戏库。上下文不足以全文读时，至少读模板/字段结构部分，模板字段是硬约束。

**不设摘要层**：曾有编译版 `agent-system-core.md` 运行态微核已删除——手写副本不随全库同步，改锁后仍输出旧口径且排在原文之前被指定先读，直接导致锁被跳过。一律读原文，不接受摘要/压缩稿/编译产物替代；摘要位置越靠前，漂移害处越大。

| 阶段 | 触发 | 必读（最小集） | 硬产出（漏 = 未执行） |
|---|---|---|---|
| P0·1 素材来源 | 任务最开始 | `../SKILL.md` 〇·1；③④ 读 `sd-recon-engine/SKILL.md` + `source-ladder.md` + `recon-evidence.md`（成卡加 `intel-card.md`） | 素材来源回显 + 写入 P0A 基准表；③④ 出《对标情报卡》经用户确认才进 P1 |
| P0A 立项 | 〇·1 锁定后 | `../SKILL.md` 〇节 + `asset-first-pipeline.md` + `asset-delivery-modes.md` | 锁回显 + 锁台账机检通过（见主手册）+ P0A 基准表（含素材来源、素材形态；默认 M1） |
| P0B 决策 | 分镜前 | `sd-decision-engine/SKILL.md` + `context-mapping.md` + `emotion-anchor-table.md` + `forbidden-zone-whitelist.md` | 情绪锚点表（情境 ID + 80/15/5 锁定机位组合 + 雷区 A/B 清单） |
| P1 剧本 | 素材锁定后（③④ 先出情报卡） | `sd-script-engine/SKILL.md` + `six-stage-pipeline.md` + `dialogue-naturalization.md`（怎么写）+ `dialogue-doctor-7d.md`（哪里不对，缺任一台词必机械）；按需 `roundtable-review.md`；成型外部剧本先读 `external-script-polish.md` | 可追溯分集剧本 + 无爽点捧杀；外来剧本另出 `POLISHED_SCRIPT.md` + `POLISH_CONFIRM_CARD.md` + `POLISH_FINDINGS.md` |
| P2 资产 | 剧本就绪后 | `sd-asset-engine/SKILL.md` + `scene-grid-template.md` + `character-portrait-templates.md` + `prop-template.md` + `asset-spatial-ledger.md` §四（含年代锚 ERA_ANCHOR）+ 世界锚卡/人物锚卡随 HANDOFF + `asset-delivery-modes.md` | 按形态产出（M0 外观档案复述块 / M1 出图提示词 + 图号 + 接线单 / M2 分批锁定）；三清单；每场景坐标系与 SET_STATE；每角色年龄锚+体型锚+身份外观（C26c/C26d）；五宫格 8 字段（内容分配/锁定模式/摄影机矩阵/摄影机参数/光照曝光/标注要求/画面纯净/风格分支）；场景母版与五宫格都出互不替代；`check_asset_blocks.py` FAIL 清零 |
| P3 分镜 | 资产锁定后 | ⓪ 分镜逻辑环 `wenxi-wuxi-storyboard-logic.md` + 表演环 `acting-direction.md`（不读 = 表演层未启动）；① 调度环 `blocking-direction.md`（坐标系→摆位→节拍闭环→权力几何→道具账→镜头策略）；② 分镜环 `sd-storyboard-engine/SKILL.md` + `short-drama-camera-system.md` + `shot-economy-and-acting.md` + `scene-space-adaptation.md` + `segment-linkage.md`；③ 图形化环 `storyboard-sheet-template.md` + `plot-deduction-grid.md`（条件必出）；④ 穿帮防治环 `blooper-prevention-playbook.md`（写画面主体/站位声明/禁止项前必读）；打戏按档全量读本档核心库（见下） | 《角色表演档案》（每主要角色五支柱 + Voice 声线锁）+ 逐场节拍表 + 文字平面图与站位声明 + 分镜稿 + 故事板图提示词（CLEAN_GRID）+ 剧情分镜格/豁免理由 + 群像声明；写进 P3 图形化交付清单，禁静默跳过 |
| P4 投喂 | 分镜定稿后 | `sd-feed-engine/SKILL.md` + `feed-mode-and-gates.md`（含与 C 系分工表）+ `asset-mapping-and-rules.md` + `model-adapters.md` §5 + `segment-splicing.md` + `prompt-feeding-checklist.md` §〇·补 8 项 + `blooper-prevention-playbook.md` | 七段式投喂稿 + 投喂层闸门与 C 系合并报告（一次 `gate_check.py`）+ 台词完整性对照记录 |
| P5 质检 | 投喂稿完成后 | `sd-qc-engine/SKILL.md` + `machine-check-manual.md` + `continuity-ledger.md` + `asset-delivery-modes.md`（按形态改判）；跑 `validate_prompt.py`（多段加 `--by-segment`）+ `check_asset_blocks.py` | 连续性台账（含素材形态）+ 机检报告（FAIL 清零）+ 看板；M0/M1 一致性门改判「与文字档案一致」，禁称图像级核验 |
| P4.5 预演故事板 | 每次 P4 交付后 | `sd-storyboard-engine/references/p45-previs-storyboard.md` | `{项目名}-预演故事板.md`：一段一节（本段要验什么 + 故事板提示词 + 看图先看三点）；只出提示词不出图，不入册不占槽；交付清单列段范围或未附理由；与 P3 故事板图禁互相替代 |

打戏按档全量核心库（禁只读引擎 SKILL.md 与招式库）：R1 `sd-real-engine`：`r1-combat-core.md` + `kinetic-chain-11.md` + `defense-evasion-rules.md` + `impact-physics.md` + `camera-action-specs.md` + `render-adapters.md`。R3 `sd-xuanhuan-engine` 9 份：`core-combat-laws.md` + `camera-specs-15modes.md` + `close-quarters-engine.md` + `xuanhuan-elements-vfx.md` + `grand-scale-domains.md` + `arsenal-moves-library.md` + `arsenal-parameter-library.md` + `character-scene-presets.md` + `epic-battlefield-protocols.md`。R2 `sd-combat-engine`：`combat-iron-laws.md` + `combat-construction.md` + `eight-sentence-masters.md` + `combat-rhythm-and-load-guardrails.md` + `impact-frame-and-banlist.md` + `vfx-rendering-mandate.md`。其余按需查各引擎 SKILL.md。

**外挂激活回执头**：凡挂载子技能产出的 P3 分镜稿与 P4 投喂稿，顶部除声明素材形态外，紧随三行回执，并从实际读取的文件摘本次选用的具体条目名（未读填不出真条目）：

```markdown
> 素材形态：M1（编号占位）
> 激活外挂：sd-real-engine（R1 写实档）+ sd-decision-engine
> 已读子库：kinetic-chain-11.md / defense-evasion-rules.md / impact-physics.md / forbidden-zone-whitelist.md
> 本段调用外挂指纹：「动力链：蹬地→拧胯→送肩」｜「防守态：格挡卸力+偏头闪避」｜「情绪锚点：E04 压迫对峙」
```

跨阶段交接：P0B 情绪锚点表 80% 核心机位组合与雷区白名单必须在 P3/P4 镜行头落地；P3 表演档案 Voice 声线锁贴入 P4「核心人物」行尾（C30c），Business 身体任务与「然而当 X」破功反应落入对应镜行；P3 故事板图七态动作相位逐格对应进 P4 镜行。

## 按需规则文件 · 触发条件台账

「按需」≠ 可读可不读：触发条件成立即必须读，不读 = 该阶段未执行。本表之外不得存在只标 ★ 而无触发条件的规则文件，新增规则文件必须同步登记本表。判定权在触发条件，不在「我记得有这条规则」；路径写全禁缩写。

| 触发 | 必须读取 |
|---|---|
| B 锁画幅锁定 | `aspect-ratio-adaptation.md` |
| D 锁 ④ 技巧型转场选用 | `creative-transition-library.md` |
| 用户启用画风锁 | `style-bible/` 8 份：`style-lock-protocol.md` → `director-to-prompt-protocol.md` → `director-param-library.md` → `style-prefix-blocks.md` → `director-style-catalog-74.md` → `style-fit-and-combat-matrix.md` → `style-archetype-taxonomy.md` → `style-bible-spec.md` |
| 调度环标 `群像：A/B` / 背景人呆滞不动像僵尸 / 公共空间多人同框 | `crowd-behavior-direction.md`（三层闸门 + 停顿-恢复曲线 + 投喂三槽位；C 类段密闭双人/打戏/纯特写不读，只写 `除 @XX 外无其他人物`） |
| 用户选用唯美 2.5D/3D CG 画风（与四格/八格无关；真人实拍/写实风严禁读） | `color-card-and-image-models.md` |
| P3 分镜拆段裁定弹性段长、防硬凑 30 秒空镜 | `duration-and-pacing-law.md` |
| 多段任务写「站位声明」末行 G8 跨段空间交接卡（C83~C85） | `cross-segment-spatial-handoff.md` |
| P1 检查视听可拍性 E37~E40、极速进场与路径消歧 | `sd-script-engine/references/shootability-and-pacing-v51.md` |
| P1 写《角色表演档案》/ P3 每场节拍表 | `acting-direction.md` |
| 特写 / 微表情 / 情绪关键拍 / 表情易崩 | `facs-micro-expression.md` + 按需 `facs-au-dictionary.md` / `facs-emotion-recipes.md`；文戏情绪递进加 `wenxi-micro-expression.md` |
| 选运行平台（WorkBuddy / 豆包 / OpenClaw / Dify） | `agent-platform-adapters.md` |
| 走五阶门控剧本路径；要情绪曲线 | `screenplay-gate-engine.md`；`emotion-beat-curve.md` |
| 建《剧组产出册》台账 / 亲缘遗传推导 | `production-ledger-handbook.md` / `character-lineage-and-sheets.md` |
| 段内切接 / 15 秒规格核查 / 顶视图机位图 / 视听文法核查 | `camera-transitions-6types.md` / `camera-specs-15rules.md` / `spatial-topview-camera.md` / `cinematic-dramaturgy-rules.md` |
| 有 OS 内心独白或 VO 旁白 | `vo-os-weaving.md` |
| 台词字数 / 语速自检 | `dialogue-speed-check.md` |
| 多段时长预算 / 三层解耦核查 | `seedance-render-engine.md` |
| P4.5 预演故事板（默认必出，豁免写理由） | `sd-storyboard-engine/references/p45-previs-storyboard.md` |
| P0/P1/P2 三级质检门禁 / 出看板 | `quality-gate-review.md` / `storyboard-board-lite.md` |
| P3 分镜设计 / P4 投喂封装（全题材通用） | `wenxi-wuxi-storyboard-logic.md` |
| 成片拉片复盘 / 穿帮归因到稿 | `blooper-prevention-playbook.md` §九闭环六步 + §一~§八归因对照；根因归到「稿子哪句没写死」，不接受「模型问题」；改稿三明治序：画面主体→站位声明→禁止项 |
| 收尾交付 / 合并文档 / 判断交几个文件 | `delivery-pitfalls.md` |
| R3 玄幻大招 / 法术特效 | `anime-ultimate-vfx-paradigm.md` |
| 选电影级视听美学预设（诗意/纪实/港派/赛博/水墨/国漫） | `audiovisual-aesthetic-presets.md` |
| 日景实拍 / 防棚拍假冷光 | `lighting-and-antifake.md` |
| ComfyUI / Canvas 工作流对接 | `comfyui-canvas-automation.md` |
| 用户点名方言配音（外挂资料） | `dialect-voice-control-dictionary.md` |
| 平台安全合规转译（强动作非血腥等） | `platform-safety-compliance-guide.md` |
| JSON 事实源校验或同源导出 | `project-bundle-contract.md`（先 `project_bundle.py validate`，再 export 到不存在的新目录） |
| 超复杂群像 / 多区调度取法（默认不用） | `spatial-reference-system-V3.md` |
| 来源登记 / 开发圣经与人物锚卡 / 分集规划与场次过渡 | `sd-script-engine/references/source-registration.md` / `story-bible-and-ip.md` / `episode-planning.md` |
| 三清单提取 / 场景跨集连续性与人群调度 | `sd-asset-engine/references/three-list-extraction.md` / `continuity-and-crowd.md` |
| R1 按需：多人战 / 真实搏击 / 组合连招 / 19 门武学 | `sd-real-engine/references/multi-opponent-rules.md` / `real-fight-techniques.md` / `technique-combo-library.md` / `martial-styles-extended.md` |
| R3 按需：神魔缠斗 / 史诗战场 / 法宝招式与参数 / 角色场景预设 | `sd-xuanhuan-engine/references/close-quarters-engine.md` / `epic-battlefield-protocols.md` / `arsenal-moves-library.md` / `arsenal-parameter-library.md` / `character-scene-presets.md` |
| R2 按需：具名招式 / 法术体系 / 终极法阵 / 预设 / 句法语料 / 双引擎适配 / 战场速查 | `sd-combat-engine/references/moves-library.md` / `spell-system.md` / `ultimate-array-library.md` / `presets-library.md` / `syntax-corpus.md` / `seedance-dual-engine.md` / `combat-cheatsheet.md` |
| 投喂扩展：工程语言清洗 / 多段连续性策略 | `sd-feed-engine/references/engineering-language-cleanup.md` / `segment-continuity-strategy.md` |
| 质检扩展：剪辑转场分段门 / 声音设计 / 后期音乐 / 规则分类放行 / 阶段验收 | `sd-qc-engine/references/editing-transition-gate.md` / `sound-design-template.md` / `post-music-sound-design.md` / `rule-taxonomy-and-verdict.md` / `stage-acceptance-table.md` |

## 快速指令路由

| 指令 | 功能 |
|---|---|
| `/写剧本` / `初始化项目` | 五阶门控剧本引擎：前提、因果节拍表、标准排版剧本 |
| `/剧组产出册` / `/生成台账` / `/数字资产包` / `/资产图册` | P2 资产：完整资产清单 → 按素材形态产出（M0 外观档案 / M1 出图提示词+编号+接线单 / M2 分批出图）→ 台账（CHR/AUD/PRP/SCN/Uxx） |
| `/素材形态` / `/接线单` | 查看或切换 M0/M1/M2；只出《素材接线单》不改提示词。权威 `asset-delivery-modes.md` |
| `/只要提示词` | 强制降 M0，去图号，一致性靠文字锁 |
| `/我图出好了` | 升 M2，登记《资产图册》切换图像级核验 |
| `/方言配音` / `/方言` | 外挂词典按地区取控制口径写进语气位音质维；非规则域 |
| `/情绪曲线` / `/情绪节拍` | 12 节拍情绪量化：张力诊断表 + 折线图 |
| `/角色资产板` / `/角色遗传推导` | P2c 第一批：T1 男女主锁脸模 → 亲缘推导 T2/T3 → 角色资产板提示词（默认只出提示词，用户明说出图才出图，见主手册 E） |
| `/顶视图` / `/机位调度` | 空间俯视平面机位图，CAM1~CAM4 + 180° 动作轴线 |
| `/做分镜` | 文戏微表情流或武戏 15 格动力链 PREVIS；多段先过 D 锁；镜长按法则 17 倒推禁等分，C13 拦雷同 |
| `/台词诊断` / `台词体检` | 角色语言指纹、七维诊断、三段式改写 |
| `/微表情` / `/表情诊断` | FACS：空泛情绪词 → AU 配方（四区+三档+时序+英文 kernel）；可产情绪库/cue 表或表情审查 |
| `/表演档案` / `/表演指导` | `acting-direction.md` 五支柱写表演主档案（含「然而，当 X——」破功句 + Voice 声线锁）→ P3 节拍表 → P4 压缩 ≤2 句进镜行；与 FACS 正交，本命令管行为与动机 |
| `/语速自检` / `/台词语速检查` | `dialogue-speed-check.md`：拆句→计数→套档→判定 |
| `/生成视频提示词` | Seedance 分层三层解耦提示词组（2.5 ≤30s / 2.0 ≤15s，画幅按 B 锁禁默认竖屏）。投喂前按序：① `seedance-render-engine` → ② `aspect-ratio-adaptation` → ③ `camera-specs-15rules` → ④ 有对白过 `dialogue-speed-check` + `wenxi-micro-expression` + `model-adapters.md` §5.2 语气位，有 OS/VO 过 `vo-os-weaving` → ⑤ 战斗段先定档（`tier-and-finisher-system.md` 〇节）再取库 → ⑥ `quality-gate-review` → ⑦ `validate_prompt.py --model 2.5\|2.0` FAIL 清零。完整序列见 `prompt-feeding-checklist.md` |
| `/导出工作流参数` | WorkBuddy / 豆包 / Canvas / API 结构化载荷，`aspect_ratio` 回填 B 锁画幅 |
| `跳过确认，直接出整集` | 极速直出（见下）：只跳过程确认，不跳锁、不跳读规则 |
| `/看板` / `编译看板` | 项目 md 编译单文件离线看板（`build_board_lite.py`，规范 `storyboard-board-lite.md`） |
| `/审查` | P0/P1/P2 质检门禁 + 声音三层电平；改稿走局部验证→联动冲突→全量审核三步并附《改动复验报告》 |
| `/拉片诊改` / `/验片` | 多模态成片/废图逆向诊断（`quality-gate-review.md` §四）：12 类翻车症状→C 码根因矩阵，产出打补丁的 V2 重抽提示词 |
| `/状态台账` / `/编译投喂` | `sd_core.py --init-state` 维护 `project_state.json`；`compile_feed.py` 编译七段式投喂稿与接线单 |

## 子技能路由（场景信号 → 路由）

| 信号 | 路由 | 边界 |
|---|---|---|
| 情境映射、用什么机位、情绪锚点、节拍表、构图雷区、正面居中能不能用 | sd-decision-engine | 选型依据在子技能；机位规格写法以 `camera-specs-15rules.md` 为准 |
| 对标爆款 / 扒一下 / 采风 / 找资料 / 题材调研 / 热点 | sd-recon-engine | 只交付《对标情报卡》，不做打分/门槛/聚簇/台账/定时抓取 |
| 小说改编、IP 开发、开发圣经、分集规划、剧本圆桌、台词诊断 | sd-script-engine | 总控五阶门控与台词七维继续有效，六阶段链是上游扩展 |
| 方言配音（粤语/东北/四川/上海话） | `dialect-voice-control-dictionary.md` | 非规则域，只服务语气位音质维 |
| 资产三清单、五宫格场景图、人物立绘、道具图、场景连续性、人群调度 | sd-asset-engine | 「图N」编号与 Asset-First 权威在 `asset-first-pipeline.md` |
| 素材形态、图在哪、要不要图号、接线单、没有参考图 | `asset-delivery-modes.md` | 编号与外观要素归 `asset-spatial-ledger.md`；投喂槽位归 sd-feed-engine |
| 场面调度：怎么站怎么走、权力关系、群戏、一镜到底还是切镜、站位对不上 | `blocking-direction.md` | 怎么写进投喂词归 `asset-spatial-ledger.md` §三 + `model-adapters.md` §5.0 |
| 文戏/日常戏分镜、机位、表演指导、镜头与运镜衔接 | sd-storyboard-engine | 投喂封装走 sd-feed-engine |
| 故事板图/面板链/关键帧；SHOT_TEXT 线稿卡/预演卡/走位平面图 | sd-storyboard-engine | 权威 `storyboard-sheet-template.md`；与五宫格场景图不得互替 |
| 预演故事板（P4.5）：附个预演、先看看这段戏、给甲方看 | sd-storyboard-engine | 权威 `p45-previs-storyboard.md`；只出提示词，独立 md；沟通资料与 P3 生产资料禁互替 |
| 打戏/武打/大招（通用武侠）、摄影机行为锁、战场群战 | sd-combat-engine | 定档表与终结技体系权威在 `tier-and-finisher-system.md` |
| 玄幻打斗/仙侠斗法/法术对轰/剑阵/法相/神魔大战 | sd-xuanhuan-engine | R3 完整规则库在子技能 |
| 真人打斗/写实格斗/警匪追逐/悬疑暗杀/喜剧打斗/多人战斗 | sd-real-engine | R1 完整规则库在子技能 |
| 转 Seedance 提示词、投喂、素材映射、多段衔接、字数超限 | sd-feed-engine | 七段式字段权威在 `model-adapters.md`；子技能管模式与投喂层闸门 |
| 连续性台账、剪辑转场分段、声音设计、BGM、机检执行 | sd-qc-engine | P0~P2 门禁权威在 `quality-gate-review.md`；`validate_prompt.py` 在总控 scripts |

打戏三档判定（先定档再路由）：通用武侠物理（古装武侠、刀剑对决、江湖门派、体术肉搏无超自然）→ sd-combat-engine；R3 玄幻仙侠（修真、法术对轰、剑阵法阵、法相、灵力、法宝飞剑、神魔大战）→ sd-xuanhuan-engine；R1 真人写实（现代格斗、警匪追逐、悬疑暗杀、喜剧打斗、儿童向、群战多人）→ sd-real-engine。混合题材（都市玄幻爆发）日常段按 R1，爆发瞬间切 R3 双轨，档位切换写清触发点（灵气收敛/光芒熄灭 → 回落写实）。

**打戏让行**：打戏档领域规则以本档规则库为准，总控 C21/C22 与跨引擎护栏为 WARN 参考不是一票否决；R1 枪战/狙击/暗杀/追车/儿童向/多人轮转、R3 大场面与术法对轰远程档、群战乱斗按豁免表放行（权威 `sd-combat-engine/references/combat-rhythm-and-load-guardrails.md` §七 + `combat-intensity-guardrails.md` §六）。保底不放行：不得整场零位移零接触无收束、相邻区间机位不得连排 ≥3 段相同。禁止为消除告警把打戏改呆（拆招式序列 / 近景对招拉远景 / 每镜硬塞慢动作 / 大场面写成一镜一动作）；豁免理由写进《改动复验报告》。几段式分段、段末定格、「接续状态」废止不作为打戏改稿依据。

## 共享契约（子技能引用不复述，复述即三套口径）

1. 锁系统只在总控定义，子技能引用不重复。
2. 七段式唯一权威 = `model-adapters.md` §5，子技能禁另立格式。
3. 资产编号「图N」/《资产图册》/《剧组产出册》走总控；禁用外部包英文编号前缀（CH/SC/PR/ST/NP）。
4. 出稿机检 `validate_prompt.py`（C1~C26 + 增量 C27~C41 / `--plugin` / `--c23` / `--combat`）在总控 `scripts/`，FAIL 清零才交付。
5. 时间轴整数秒；Seedance 2.5 / 2.0 语法彻底分开禁混写。
6. 决策层《情绪锚点表》是分镜层输入，80% 核心组合为锁死项。
7. 投喂层闸门不是另一套质检：闸门只管 C 系没有的七类（节奏档位/台词时长/段级字数/交接话术/图号上限/图号越库/素材形态），其余判据由 C 系唯一实现；出稿只跑一次 `gate_check.py`。
8. 台词承接：分镜层默认全量承接上游台词，精简须出清单经用户确认；投喂层跑台词完整性对照；任一层不得静默删台词。
9. 素材来源由用户锁定，采集规程权威在 sd-recon-engine；情报卡是来源不是设定依据，进剧本层保留 T1/T1.5/T2 分级禁 T2 升格为事实；轻量版边界不扩张。
10. 场面调度分两层：决策层（怎么站、权力怎么用空间说、何时切镜）→ `blocking-direction.md`；执行层（怎么写进提示词）→ `asset-spatial-ledger.md` §三 + `model-adapters.md` §5.0。图写在导演稿里，字写在投喂词里——投喂词禁任何形式的图（ASCII 草图/坐标表/俯视图/初始图+位移链）。下游只读继承。
11. 故事板图 ≠ 五宫格场景图 ≠ HTML 看板 ≠ 15 格 PREVIS ≠ SHOT_TEXT 卡 ≠ P4.5 预演故事板，互不替代（对照表 `storyboard-sheet-template.md` §〇 §11.1）。故事板图每段一张，格数由动作复杂度定禁机械凑九宫格；默认文戏 2×2 ≥4 格 / 打戏 2×3 ≥6 格；出口帧 = 下段入口帧；必出 CLEAN_GRID 无文字版；面板边界 ≠ 剪辑点；逐格落进投喂镜行。SHOT_TEXT 卡给人看，不进投喂、不入册、不占素材槽。
12. 素材形态：本包不持有图，M0/M1/M2 每次交付首行声明，四铁律见主手册；门禁 1~5 按形态改判（`asset-delivery-modes.md` §二），门禁 6 改动后复验不受形态影响；A 轴与 M 轴正交按实际条件判不取最高档。
13. 方言词典非规则域：不进权威表、不设门禁、不参与机检；方言听感作语气四维音质维叠加，不新增字段/段。

## 极速直出模式

极速直出后台静默执行全套工业约束，前台直接输出无后台词污染的成品。严格模式（默认）五锁 + I 锁全部必须用户指定，未指定停下询问。极速模式（用户说 `跳过确认，直接出整集`）只允许 〇·1 素材来源按需求软推断并在交付首行写明推断结果；A 模型、B 画幅、C 交付、D 段缝仍必须用户指定或确认，不推断不默认——A/B 决定下游产物格式推错整包作废，C 决定交付件替猜可能白编译看板。需求无 A/B/C 信息时极速模式仍停下来问：「跳过确认」只跳过程确认，不跳锁、不跳读规则。

极速编排顺序：〇·1 定来源（对标/参考某剧/最近什么火 → ③④ 加读 sd-recon 先出情报卡；小说/原著 → ②；否则 → ①）→ A/B/C/D 锁确认 → 决策引擎出情绪锚点表 → 剧本六阶段（已有剧本可跳）→ 素材形态默认 M1 并首行声明 → 资产三清单按形态产出（核心场景另交坐标系与 SET_STATE）→ 调度环（坐标系→平面图→摆位→节拍闭环→权力几何→道具账→镜头策略）→ 文戏分镜（群像 A/B 加读 `crowd-behavior-direction.md`，每个可见的人派一件自己的事，`（在场）` 升级为 `（在场·事务：）`、站位声明四要素升五要素）/ 打戏按档分流 → 图形化环（故事板图每段一张 CLEAN_GRID + 剧情分镜格条件必出，逐段写进交付清单，不出写豁免理由）→ 投喂闸门封装 → 质检台账+机检 → 看板输出。

## Detail Files

- `master-handbook.md` — 锁、预算与交付、素材形态、画风锁与工业法则 0~28；开工与查法则时用 `muse.read` 打开。
- `master-handbook-checks.md` — C 系机检门、子码身份与分级处置；查机检码时打开。
- `../SKILL.md` — 入口与最新硬门；每次开工先读，与本册冲突以它为准。
