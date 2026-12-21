# Changelog — 版本变更日志

> 当前版本 **0.36.7（2026-09-30）**，与 `SKILL.md` / `CONSTITUTION.md` / 双 README 版本行一致；升版本时这五处同步，当前版本号须与 git tag 一致。
> 每次 git commit 涉及实质改动时更新本文件：改当前状态与版本索引，完整条目按文末模板写进对应版本段的 history 文件顶部（新版本段另建文件并在 Detail Files 登记），写清动机、内容、影响范围、迁移指南；升版本时再同步当前版本号。
> 0.1.0–0.36.7 的完整条目在文末 Detail Files 按版本段存放；本文件只保留当前状态、迁移规则与版本索引。新旧条目冲突时以新者为准。

## 当前状态（截至 0.36.7）

- **形态**：38 案例技法库 × 六角色（Director / Writer / Art Director / DP / VFX / Sound Designer，另有 Model Compiler）× 8 阶段 + 1 预留管线；中英双 README（`README.md` / `README.en.md`），MIT LICENSE（© 2026 Jiang Yong Luo，0.36.2）。
- **管线骨架**：Phase 1 含参考视频拆解子流程（步骤 2.5：获取→逐镜头拉片→用户校准→六维聚合 narrative / cinematography / color+scene / character / sound / vfx，下载失败告警不猜测）；Phase 3.5 风格定样为条件性子阶段；Phase 6 显式询问是否生图；Phase 7 有 HTML storyboard 唯一最终确认门禁（确认/就地修改/定向重生成/完整回退，30s 默认通过），导出（分镜 Excel / 文学剧本 HTML / 封面）在门禁通过后才询问执行，封面建议发布前生成、零费用、不依赖 `model_compilation`；Phase 7.5 为模型编译层；Phase 8 仅预留（下游工具引导，只引导不执行，未建设）。
- **模型编译层（0.30.0 起）**：`references/model-compiler.md` 是只读消费者，不改上游、不发网络请求；六段式 prompt、character/product/graphic 三套 5 槽分配、质量标记 GOOD/DEGRADED/INSUFFICIENT（INSUFFICIENT 暂停等用户确认）、`prompt_trace` 存主 JSON；Fast-Track 不纳入 Phase 7.5；Phase 7 确认后自动进入编译并导出编译预览 HTML 二次确认，模型选择在 Phase 7 前置（子步骤 6.5）。旧 `seedance-model-compiler.md` 已删除并入此文件。
- **角色与场景数据**：`script.character_bible[]`（identity + voice，Phase 2 Writer 产出）是角色身份权威源，AD 翻译为视觉、Writer/Sound 直接消费，不再从 `visual_profile` 逆推；`director_notes.has_characters`（bool/null）由管线 Phase 1 提取；`visual_dev.scene_composition[]` 为通用场景搭建基础层，sci-fi 的 `world_building` 在其上叠加；色调须给 `visual_cause`（光的方向/色温/强度/大气），禁止只用情绪形容词；Director 审核分 CRITICAL / SUGGESTION / NITPICK（NITPICK 不消耗 loop 配额，CRITICAL 两轮未修复→REJECT）；角色消费的 HOW 细节下沉到各 role doc 技法子节，Agent Prompt 只声明读什么、参考哪节；场景参数住在 scene doc，新增场景只需建 `references/scenes/<type>.md` + 在 `SKILL.md` 路由树加一行（`SCENE_TYPES` 以路由树为唯一权威源，`build_index.py` 动态解析）。
- **参考图与资产（0.31.0–0.33.0）**：顶层 `file_registry` 是全管线参考图注册表（file_id / local_path / role / weight / source / credit / origin_url），旧 `model_compilation.file_registry` 双轨读取兼容；条目可带 `asset` 三键——`asset_type`（character / product / key_shot / prop 预留）、`asset_id`（char_ / prod_ / shot_ / prop_ 前缀）、`is_canonical`（每资产至多 1，角色优先级：用户原照 > 生成图），无 `asset` 键的旧条目按既有命名解析；Phase 3.5 有资产生成门禁（先候选清单、用户决策是否生成及范围）；`storyboard[].refs_used` 记录 panel 生成输入溯源，`model_compilation.shots[].panel_id` 是 first_frame_ref 解析键；免版权实景图源降级链为 Wikimedia Commons（免 key）→ Unsplash/Pexels/Pixabay（会话级 key）→ 请用户补充，须标注来源并下载本地化；权威规则在 `references/reference-image-over-text.md`。
- **生图路由（0.32.0，解耦不锁模型）**：先让用户选生图模型（`image_gen.target_model` 为自由字符串、无 enum），skill 无参数的模型查其官方文档；中枢是 `references/image-gen-routing.md`。Seedream 已实测钉定（2026-09-29，Windows / arkcli v1.0.1）：参考图通道只能用 `--input 'ref:file://D:/<正斜杠路径>'`（两斜杠+盘符，单/双参考均可），`@路径`、`file:///`、`data:` 全部失败；Seedream 4.5 `--modality image`、`--size 2048x2048`（下限约 3.69M px），输出固定名 `ark-gen.jpeg` 须改名，「AI生成」水印去不掉（`--watermark=false` 无效）；dry-run `validated: true` 不代表真能跑，以真实运行为准。ComfyUI 适配为归纳、未实测；视频侧本地通道未实测。
- **字幕层（0.34.0 + 0.36.1）**：顶层 `subtitles[]` 与故事板解耦，panel 为主挂载、scene 兼容，属性最小集 serif/sans · bottom/top/center · zh/en/bilingual，文案默认由 dialogue 派生；**字幕不进 video prompt**，只编译为 `model_compilation.subtitles[]` 烧录 spec（SRT 为后续可选）；`validate_state.py` Phase 7 有非阻塞软检查（panel_id 悬挂、无 panel_id 未绑定均警告）。
- **音频层（0.35.0–0.35.1）**：`references/audio-gen-routing.md` 定义 R1 native / R2 external / R3 none / R4 mixed 四条路线，Phase 5 末尾询问路线，执行边界仅编译指令 + 编译后引导，须提示商用授权；顶层 `audio_gen` 登记路线与 music/voice/sfx，`sound.narration` 为 8 参数对象，`file_registry` 的 `asset_type` 含 `audio`。两处适配只按官方文档回填、**未实测**：MiniMax Music 3.0（`POST https://api.minimax.cn/v1/music_generation`；注意 2026-08-20 起付费接口不对新用户开放、免费接口停止，替代为 MiniMax Audio 产品或开源 `MiniMax-Music3`）与火山 DoubaoVoice TTS（`POST https://openspeech.bytedance.com/api/v3/tts/create`，`seed-audio-1.0`，单次 ≤120s，支持词级时间戳）；参数表见历史详情 0.35.1。
- **Schema 与命名**：`assets/schemas/project-state.json` 为唯一共享接口，历次扩展全为 additive/optional；`storyboard[].layout` 枚举含 extreme-wide / extreme-close-up / medium-close-up（0.36.0，生成门禁仅依赖 wide / establishing）；`vfx.transitions[].to_scene` 可为 null；`characters[]` 与 `palette[]` 均支持双形态（单角色 object/群体 array、swatch/场景级）。旧命名 `color_palette`→`palette`、`mood_references`→`style_refs`、`character_design`→`characters`、`narrative_structure`→`structure` 已全仓统一，旧名保留双轨读取（deprecated）；声音旧文档名 sfx_map / silence_strategy / reference_tracks 已废止、旧测试数据不迁移；新写入一律用新名与顶层路径。
- **元数据与质量门**：`metadata/registry.yaml`、`dependencies.yaml` 已删除（0.26.0），改为工具驱动——`scripts/inventory.py` 出动态清单，`scripts/build_index.py --check --deps` 查死链；`metadata/fields.yaml` 保留（enum_values 为自动生成标注），`metadata/phase_gates.yaml` + `scripts/validate_state.py` 做 Phase 2–7 门禁（退出码 0=PASS、1=BLOCKED，输出 BLOCKERS/WARNINGS/INFO）。案例 `INDEX.md` 由 `build_index.py` 从案例 YAML frontmatter 生成，**禁止手动编辑**；新增/改案例后跑 `--check` 再 `--write`。GitHub Actions 质量门（0.36.3，`.github/workflows/quality-gate.yml`，Python 3.11）每次 push/PR 跑全脚本语法检查、死链门禁、示例×schema 契约校验。已知维持现状项：约 180 条技法相似警告多为跨角色通用词误报、未清理；`SKILL.md` 不再强制 ≤3,000 字符（0.31.0 用户指示，效果优先）。
- **案例库**：38 个案例（film / commercial / short-film / music-video / animation / documentary / experimental 类型全覆盖），每案按 `_TEMPLATE.md` 以 5 角色维度拆技法；LJZ-COFFEE 与 PUDONG-CAT 带逐镜头拉片附录（分镜帧在 `references/cases/assets/`，校准流程：先拉片表→用户确认→抽帧→逐张 vision 验证；两案 vision 分别纠正 video_analyze 误识 6 处与 9/28 处，误识率不可忽视）。两个示例项目在 `assets/examples/`（studio-ad-full「光影之间」、sci-fi-short「最后的记忆贩」），可按各自 README 命令再生全部产出；Excel 导出需 `pip install openpyxl`。
- **仓库门面（0.36.2–0.36.7）**：双 README 顺序为「实测成片」在「项目实测」之前（成片优先）；实测项目 guangdong-slipper《把广东省拖拍成奢侈品大片》90s 全链路的截图、在线预览包（分镜/编译预览/文学剧本/拉片表，`docs/preview/`，自包含）与 3 段渲染镜头（GIF 内联 + MP4 在线播放，共渲染 13 镜选 3）已上架，`.nojekyll` 让 Pages 静态直出，`.gitignore` 对 docs 图片/MP4 有白名单例外。

## 迁移规则（汇总）

- 0.1.0 以来无破坏性变更：新字段全 optional、枚举只放宽，旧 Project State 零迁移可继续用；不想用新层（Phase 7.5 编译、字幕、音频、资产键）直接跳过即可，无字幕/无声音项目行为不变。
- 唯一需要动作的历史迁移已完成：案例 frontmatter 迁移（0.25.0，38 案自动完成），无需再做任何事。

## 版本索引

完整条目见 Detail Files；此处每版一行，便于定位。

- **0.36.x（2026-09-29~30）门面与收尾**：0.36.7 README 实测成片前置；0.36.6 实测成片上架（3 段 GIF+MP4）；0.36.5 拉片表上架在线预览；0.36.4 项目实测画廊 + GitHub Pages；0.36.3 GitHub Actions 质量门；0.36.2 双语 README 重写 + MIT LICENSE；0.36.1 validate_state 字幕绑定软检查；0.36.0 layout 枚举 additive 扩展。
- **0.33–0.35（2026-09-29）资产/字幕/音频三层**：0.35.1 音频适配参数按官方文档回填（MiniMax/火山，未实测）；0.35.0 音频路线 + 解耦（需求 C）；0.34.0 字幕解耦层 + 故事板联动（需求 B）；0.33.0 参考图/生图产物资产化（需求 A）。
- **0.30–0.32（2026-06-29~09-29）编译层与参考图链**：0.32.1 schema script 段补缺 + 文档一致性；0.32.0 生图模型路由解耦 + Seedream 实测钉定；0.31.0 参考图引用链 + 免版权图源 + 编译确认 + 模型选择前置；0.30.4 schema 还债收尾 + 旧命名全仓统一；0.30.3 封面生成触发时机声明；0.30.2 Phase 7 导出移到确认门禁后；0.30.1 Phase 6/7 确认门禁 + Phase 8 预留；0.30.0 Phase 7.5 模型编译层新增。
- **0.26–0.29（2026-06-18~29）角色闭环与拆解管线**：0.29.0 AD visual_cause 反主观化 + Phase 3.5 风格定样 + SKILL.md 瘦身 + 审核三级分类；0.28.0 参考视频拆解管线 + 案例拉片层（LJZ-COFFEE、PUDONG-CAT）+ 死链接修复；0.27.1 Director 门控角色专项审核；0.27.0 character_bible 角色身份层跨角色闭环 + 聚合维度 5→6；0.26.3 角色消费 HOW 下沉技法库 + Sound 角色消费；0.26.2 Director Vision 加核心场景/地点 + Writer/DP 场景与角色消费；0.26.1 scene_composition 通用场景搭建 + 场景文档视觉策略参数；0.26.0 场景参数下沉 + SCENE_TYPES 动态化 + 元数据工具化（删 registry/dependencies）。
- **0.20–0.25（2026-06-16~17）案例扩充与索引自动化**：0.25.1 场景类型硬校验；0.25.0 INDEX.md 自动化（build_index.py + frontmatter 迁移）；0.24.0 CHANEL-NO5-FILM / COCA-COLA-HAPPINESS-FACTORY / APPLE-EVENT-LOGO / PIXAR-LOGO（32→38 案）；0.23.0 NIO-10TH-LOGO；0.22.0 ACHROMA；0.21.0 MACHINE-HALLUCINATION；0.20.0 APPLE-EDUCATION / APPLE-EVENT-HIGHLIGHTS。
- **0.10–0.19（2026-06-15~16）案例库成型**：0.19.0 APPLE-FLASH（双片对比，video_analyze 须 H.264、YouTube 用 android client 绕 bot 检测）；0.18.0 IPAD-AIR-M4 / IPHONE-AIR（无 0.17.0）；0.16.0 MACBOOK-NEO；0.15.0 IPHONE17PRO；0.14.0 PUDONG-CAT；0.13.0 BJIFF-SWIFT；0.12.0 VOLCENGINE-FL；0.11.0 LJZ-COFFEE；0.10.1 LOUVRE-MAP；0.10.0 OKGO-TOM / PIPER / KOYAANISQATSI（类型 8/8 全覆盖）。
- **0.1–0.9（2026-06-12~15）奠基**：0.9.0 阶段门禁验证系统（phase_gates.yaml + validate_state.py）；0.8.1 README 场景表 + 生图指南/工具矩阵扩展；0.8.0 HONDA-COG / GUINNESS-SURFER / APPLE-1984 / IKEA-LAMP；0.7.0 OLDSPICE-MAN / JOHNLEWIS-PENGUIN / SONY-BALLS / VOLVO-SPLIT；0.6.0 WKW-ML / WANDERING-E / PACIFIC-RIM；0.5.0 APPLE-WH / NIKE-YCS / APPLE-DB / COSMOS-L；0.4.0 两示例项目；0.3.0 脚本+模板+导出（format_script / storyboard_grid / prompt_assembler / export_html / export_xlsx / moodboard_compare）；0.2.0 角色+场景+管线+媒体文档（default/fast-track 双管线）；0.1.0 宪法 + SKILL 路由 + project-state schema + BR2049 首案 + 三层元数据。

## 未来版本模板

```markdown
## [X.Y.Z] — YYYY-MM-DD

### 新增 / 修改 / 删除
- 

**影响范围**：受影响的文件与字段。
**验证**：实际跑过的检查与结果。
**迁移**：无 / 需要迁移的内容与步骤。
```

## Detail Files

- `~/workspace/custom-skills/local-muse-video-skill/metadata/changelog-history-0.30-0.36.md`：0.30.0–0.36.7 完整原始条目（编译层、参考图/资产/字幕/音频层、Seedream 实测参数、音频适配参数表、质量门与门面）。查某版的背景、文件清单、验证记录或参数细节时用 `muse.read` 打开。
- `~/workspace/custom-skills/local-muse-video-skill/metadata/changelog-history-0.20-0.29.md`：0.20.0–0.29.0 完整原始条目（案例扩充、INDEX 自动化、元数据工具化、character_bible、拆解管线与拉片层、visual_cause）。查这些机制的决策过程与纠正记录时用 `muse.read` 打开。
- `~/workspace/custom-skills/local-muse-video-skill/metadata/changelog-history-0.01-0.19.md`：0.1.0–0.19.0 完整原始条目（奠基、脚本与模板、门禁系统、首批案例逐案技法清单）。查早期设计决策或某案例的收录理由时用 `muse.read` 打开。
