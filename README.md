# 淑婷的 Muse 技能库（私有备份）

![仓库预览图](preview.png)

本地安装技能包 **131 个**，内含 **195 个 SKILL.md**。2026-12-21 盘点导出。

## 说明

- 本仓库是私有备份：文件树含技能文本源码（SKILL.md、references、脚本、配置）；图片/字体/音频等二进制资产在 Release 分卷里（见下）。不含 .venv/node_modules 运行环境与语音模型，均可重装/重新下载。
- 去重核查：195 个 SKILL.md 内容哈希与名称均无重复，未删除任何技能。功能相近者为不同版本，见各条标注。
- 每个技能的标注见下表；机器可读索引见 `skills-index.json`（含子技能清单、文件数、许可证、来源链接）。
- 系统自带技能不在本仓库内。

## 资产备份（Release）

- [技能资产备份 2026-12-21](https://github.com/shuting52/shuting-muse-skills/releases/tag/assets-2026-12-21)：1097 个图片/字体/音频/示例文件，共 638.5MB，分 15 卷 zip（part01–part15），每卷可独立解压。
- 恢复：克隆本仓库后，把 15 卷全部解压到仓库根目录，与 `skills/` 合并；再把 `skills/` 下各技能目录放回本地 `custom-skills/` 即可。

## 分类统计

| 分类 | 技能包 | SKILL.md |
|---|---:|---:|
| 自研/系统学习 | 12 | 12 |
| 其他本地安装 | 33 | 36 |
| Dasheng 大圣 | 11 | 11 |
| Eric | 2 | 2 |
| Loomi 技能站 | 59 | 120 |
| Muse 视频 | 7 | 7 |
| Nana 剧作 | 2 | 2 |
| Vane | 5 | 5 |

## 自研/系统学习（12）

| 技能 | 用途标注 | 子技能 | 文本文件 | 许可证 | 目录 |
|---|---|---:|---:|---|---|
| android_compose_prepush | Android Compose Pre-Push Check | 1 | 2 | 无 | `skills/android_compose_prepush/` |
| android_crash_diagnosis | Android Crash Diagnosis | 1 | 2 | 无 | `skills/android_crash_diagnosis/` |
| desktop_release_smoke_gate | Desktop Release Smoke Gate | 1 | 2 | 无 | `skills/desktop_release_smoke_gate/` |
| external_real_generation_routing | External Real Generation Routing | 1 | 2 | 无 | `skills/external_real_generation_routing/` |
| face_swap_variant_discipline | Face Swap Variant Discipline | 1 | 2 | 无 | `skills/face_swap_variant_discipline/` |
| grok_x_search | X Search via Grok Build | 1 | 7 | LICENSE | `skills/grok_x_search/` |
| mobile_video_phone_delivery | Phone-ready video delivery | 1 | 2 | 无 | `skills/mobile_video_phone_delivery/` |
| muse_daily_video_generation | Muse Daily Video Generation | 1 | 2 | 无 | `skills/muse_daily_video_generation/` |
| named_scope_only_editing | Named Scope Only Editing | 1 | 2 | 无 | `skills/named_scope_only_editing/` |
| recovered-skill-notes | Recovered skill notes | 1 | 8 | 无 | `skills/recovered-skill-notes/` |
| telegram_watchdog_timecheck | Telegram Watchdog Time Check | 1 | 2 | 无 | `skills/telegram_watchdog_timecheck/` |
| x_post_fetch | Read X Posts and Threads | 1 | 2 | 无 | `skills/x_post_fetch/` |

## 其他本地安装（33）

| 技能 | 用途标注 | 子技能 | 文本文件 | 许可证 | 目录 |
|---|---|---:|---:|---|---|
| local-active-learning-loop | 轻量主动学习三层回路（Eric 教程第5/8篇本地落地，2026-12-14）：遇真缺能力时三路分诊→注册表优先找源→隔离扫毒→单页确认→账本计数（用满5次改满2次才升级成技能）→90天剪定。触发语：主动学习、学新技能、找现成工具、skill_guard、技能体检、周体检。 | 1 | 3 | LICENSE | `skills/local-active-learning-loop/` |
| ad-restyler | >- | 1 | 2 | LICENSE | `skills/local-ad-restyler/` |
| local-after-work-red-heel-transform | 下班红色高跟鞋职业装变装视频 | 1 | 3 | 无 | `skills/local-after-work-red-heel-transform/` |
| local-ai-ecommerce-video | 把一个产品变成一条可直接发布、可挂小黄车的 AI 电商带货短视频。覆盖定位、选品、脚本、素材、配音、剪辑、发布、复盘八段，全流程本地可跑、可批量复制。 | 1 | 6 | 无 | `skills/local-ai-ecommerce-video/` |
| local-animation-video | 用 Muse 做动画视频：Remotion / Motion Canvas / Manim 出成片，Motion / Anime.js / Shifty / TweenJS 做动效，Two.js / Konva / Lottie 做 2D，Three.js / Babylon.js / LUME 做 3D，Proton | 1 | 1 | 无 | `skills/local-animation-video/` |
| local-ascs-free-proxy-node | ASCS 免费节点自建 | 1 | 3 | 无 | `skills/local-ascs-free-proxy-node/` |
| character-turnaround-master-pro | 三视图角色设定大师 PRO V3.0；上传人物参考图锁定身份一致性，生成 FRONT / SIDE / BACK 全身三视图 + 3x3 九宫格表情动作，输出中英双语完整 Prompt、Negative Prompt 与一致性质检。触发语：三视图、角色设定、character sheet、turnaround、九宫格表 | 1 | 4 | 无 | `skills/local-character-turnaround-master-pro/` |
| cinematic-sci-fi-director | Plan and produce original cinematic science-fiction short films, AI-generated videos, technology concepts, storyboards, cinematic image prompts, shot-by-shot vi | 1 | 22 | 无 | `skills/local-cinematic-sci-fi-director/` |
| app_design_skill | APP设计Skill（v7）：真·视觉 DNA v4（可爱 3D 黏土风＋弥散渐变＋引导页 coach mark＋性别选择 8 版式＋集卡骨架＋付费订阅 9 版式＋关键词筛选 7 版式＋底部TAB 7 套图标＋卡片设计 8 版式，来自用户提供的 92 张正文截图实测 + 3 个通用组件）＋ ① 51 个通用组件的设计  | 1 | 30 | LICENSE | `skills/local-clay-design-style/` |
| colab-rvc-singing | >- | 1 | 5 | 无 | `skills/local-colab-rvc-singing/` |
| local-comedy-dialogue-video | 把一个选题变成一条可直接发布的 AI 搞笑对话视频。覆盖剧本、画面、配音、合成、发布五段，全部本地可跑、可批量复制。 | 1 | 6 | 无 | `skills/local-comedy-dialogue-video/` |
| dance-video-ref2v | Use when the user wants to create a short dance video whose dance style, tempo/speed and fluency match an uploaded or linked reference dance video, by first pre | 1 | 17 | 无 | `skills/local-dance-video-ref2v/` |
| douyin-open-cli | 使用 douyin-open-cli 完成抖音开放平台扫码授权、作品列表与文本查询、收藏作品查询，以及 CLI 帮助和版本管理；不用于抖音内部研发平台或任意第三方 CLI。 | 1 | 5 | 无 | `skills/local-douyin-open-cli/` |
| dreamina-canvas-cli | 通过即梦（dreamina-canvas）完成图片、视频、音频与 3D 模型创作及即梦画布管理，涵盖授权、生成、编辑与结果交付，支持文生图、图生图、文生视频、多模态参考视频、首尾帧视频、智能配音、音乐生成、文生 3D 与图生 3D。用户提出图片、视频、音频、3D 模型、影视或短剧等创作需求，或明确提到即梦、Dreami | 3 | 27 | 无 | `skills/local-dreamina-canvas-cli/` |
| local-face-lock | AI 捏脸到锁脸的全流程：选定一张脸部参考图并锁定为身份基准，之后所有人像生成都保持同一张脸（脸型、五官、长相严格一致），发型、妆容、服装、动作、场景、画质按每条场景提示词来画。附 10 套可直接复制的场景提示词与锁脸心得。 | 1 | 1 | 无 | `skills/local-face-lock/` |
| female-portrait-director | Generate, visually expand, optimize, diagnose, and route structured AI image prompts for adult female portraits. Use for lifestyle, curve-focused, fashion, orie | 1 | 63 | 无 | `skills/local-female-portrait-director/` |
| firecrawl | \| | 1 | 1 | 无 | `skills/local-firecrawl/` |
| local-image-prompt-reverse | - 用 `muse.read` 把用户给的图片读进上下文，逐层拆解，不凭印象编造。 | 1 | 2 | 无 | `skills/local-image-prompt-reverse/` |
| video_deconstruction | 拉片：以1:1复刻为目标，全维度逐镜头拆解用户上传的视频，输出复刻提示词并逐镜头生成验证一致性。全域类型覆盖：AI电商、影视短剧、动作模仿、白模视频等。用于视频拉片、镜头学习、复刻重拍；不做视频剪辑。 | 1 | 22 | 无 | `skills/local-lapian/` |
| liquid-glass | Add liquid glass UI to a React app with Liquid Glass UI (bilalgursen/liquid-glass) — copy-paste components, one verb each: glass buttons (press), async action b | 1 | 15 | LICENSE | `skills/local-liquid-glass/` |
| local-memory-curator | 整理 AI 助手的长期记忆：把杂乱记忆统一成「时间戳 + 信息」格式，按判断机制打标，归入大类文件，并维护总入口文件的详细路由表与流水账。当用户说「整理记忆」「记忆太乱了」「把记忆归类一下」「新增一个记忆大类」「清理一下过时记忆」，或抱怨找不到某条记忆、记忆重复或过时时，必须使用本 skill。本 skill 自带完整 | 1 | 2 | LICENSE | `skills/local-memory-curator/` |
| local-prompt-generator | 把用户的一句自由描述变成 6 个差异化高质量人像摄影提示词。方法是基因拆解 + 锁定-随机双轨：用户明确指定的参数（脸型、肤色、发型、核心穿搭单品、场景、风格）在 6 个输出里全部锁死保持一致；没指定的参数从随机池抽取，6 个输出在视角、动作、光线、穿搭、表情、后期风格六个维度上强制不重复，一次拿到 6 种拍法。完整设 | 1 | 3 | 无 | `skills/local-prompt-generator/` |
| universal-real-life-emoji-sticker-sheet | 根据用户上传的参考人物图片，创建具有稳定人物身份、统一视觉风格、 明确情绪动作和准确文字的真人社交表情包贴纸合集。 支持3×3、4×4、5×5等宫格布局，以及上班、外卖、可爱、搞怪、 恋爱、日常、节日、社恐、打工人等主题。 | 1 | 3 | 无 | `skills/local-real-life-emoji-sticker-sheet/` |
| scrapling-guide | Scrapling抓取框架使用边界与待装说明（D4Vinci/Scrapling）：动态页抓取转Markdown、会话型MCP工具、反检测。触发语：Scrapling、扒动态页、抓取转Markdown。当前仅文档、未装依赖，装前须用户确认386MB依赖与浏览器下载。 | 1 | 1 | 无 | `skills/local-scrapling-guide/` |
| directing-stickman-videos | Turn topics, requirements, articles or scripts into stickman videos. Director mode creates approved storyboards and standalone video prompts; Autopilot mode pro | 1 | 51 | 无 | `skills/local-stickman-video-director/` |
| sweety-cover-lettering | 花字写真社——把一组人像做成花字作品封面。给一张或一组照片，按动作、衣服和环境选主图，配中文主标题（花字）与贴在人物/副照旁的小段文字（题签），默认 3:4 竖版，可作写真集扉页、穿搭首图、旅行相册开篇。触发语：花字写真社、做封面、花字封面、人像封面、写真封面、sweety-cover-lettering。 | 1 | 2 | 无 | `skills/local-sweety-cover-lettering/` |
| local-ui-micro-interactions | 把一句交互想法扩展成可直接投喂 AI、也可直接交付开发的完整动效规格。 | 1 | 4 | 无 | `skills/local-ui-micro-interactions/` |
| local-universal-design-master | 全域视觉设计与 AI 生图大师（原稿 `universal-design-master` v2.0.0，完整原文见 `references/original.md`）。用户只说一句“我想做什么”，就负责理解需求、确定视觉方向、匹配模板、生成专业 Prompt，并默认直接进入图像生成。覆盖艺术字、Logo、品牌、情侣、姓 | 1 | 3 | 无 | `skills/local-universal-design-master/` |
| local-unrestricted-image-studio | 无限制写实生图工作室 · 复刻技能（unrestricted-image-studio） | 1 | 3 | 无 | `skills/local-unrestricted-image-studio/` |
| video-use | Edit any video by conversation. Transcribe, cut, color grade, generate overlay animations, burn subtitles — for talking heads, montages, tutorials, travel, inte | 2 | 37 | LICENSE | `skills/local-video-use/` |
| voice-clone-tts | Clone a voice from a short reference clip and speak any text with it, using VoxCPM2 through the free public OpenBMB demo. Use when the user wants a voice note / | 1 | 7 | 无 | `skills/local-voice-clone-tts/` |
| local-voicestudio-voice-clone | VoiceStudio 安装与声音克隆 | 1 | 1 | 无 | `skills/local-voicestudio-voice-clone/` |
| xialingguo-ip | 夏林果真人 IP 封面设计 Skill；调用后先通过一问一答收集标题、风格、视觉重点、真人姿势和素材，再为 AI、Web 出海与效率类内容生成封面。 | 1 | 3 | 无 | `skills/local-xialingguo-ip/` |

## Dasheng 大圣（11）

| 技能 | 用途标注 | 子技能 | 文本文件 | 许可证 | 目录 |
|---|---|---:|---:|---|---|
| local-dasheng-blocked-video-generation-pivot | Handle a Blocked Video Generation | 1 | 2 | 无 | `skills/local-dasheng-blocked-video-generation-pivot/` |
| de_ai_writing_check | 去AI味自检：给 Aiden 写 X 帖子/文案交付前，先过四维检查（具体性、立场性、节奏感、信息增量）并按原则改写。Use before delivering any post copy, caption, or long-form draft for Aiden, and when he asks to 去AI味  | 1 | 2 | 无 | `skills/local-dasheng-de-ai-writing-check/` |
| local-dasheng-fixed-character-segmented-video | Fixed-Character Segmented Video | 1 | 2 | 无 | `skills/local-dasheng-fixed-character-segmented-video/` |
| free_api_second_brain | 免费 API 第二大脑：批量文案、快速翻译、第二意见、代码审查等可外包的文本活，优先调免费外部模型（Groq 已接通），省主模型词元；Gemini 已装但需付费才开。Use when a task is bulk/repetitive text work, a second opinion is wanted, or  | 1 | 2 | 无 | `skills/local-dasheng-free-api-second-brain/` |
| local-dasheng-guided-local-software-setup | Guided Local Software Setup | 1 | 2 | 无 | `skills/local-dasheng-guided-local-software-setup/` |
| long_prompt_cinematic_video | Make cinematic slow close-up beauty/atmosphere videos with an ultra-detailed long prompt written as a director's storyboard plus physics-continuity spec. Use wh | 1 | 2 | 无 | `skills/local-dasheng-long-prompt-cinematic-video/` |
| local-dasheng-playable-toy-game | 可玩小游戏 · Playable Toy Game | 1 | 2 | 无 | `skills/local-dasheng-playable-toy-game/` |
| post_to_skill | Aiden's standing pipeline for turning a good X post/tutorial into (1) his own original viewpoint post and (2) a working custom skill. Use when Aiden sends or pi | 1 | 2 | 无 | `skills/local-dasheng-post-to-skill/` |
| real_person_video_prompts | 真人视频提示词分类与写法：自拍Vlog、男友POV、复古、时尚特写、电影剧情、换装转场、纪录片、舞蹈、东方美学。Use when Aiden asks 做真人视频、美女视频、自拍/街拍/Vlog感视频，或要按分类选真人视频提示词结构。 | 1 | 2 | 无 | `skills/local-dasheng-real-person-video-prompts/` |
| video_remake_1to1 | Remake a viral reference video 1:1 with Muse video generation. Measure hard numbers first (duration, cuts, coordinates, beats), pick the prompt tier by shot typ | 1 | 3 | 无 | `skills/local-dasheng-video-remake-1to1/` |
| local-dasheng-viral-video-remake | Viral Video Remake | 1 | 2 | 无 | `skills/local-dasheng-viral-video-remake/` |

## Eric（2）

| 技能 | 用途标注 | 子技能 | 文本文件 | 许可证 | 目录 |
|---|---|---:|---:|---|---|
| eric-100-skill-catalog | Eric教程100个Skill分类目录与10套中文模板速查：视频创作、写作去AI味、增长营销、SEO、商业、设计、效率、职场、生活财务9大场景。触发语：100个Skill、Skill目录、深度比价、去AI味改写、UGC短片、每周复盘、清理收件箱、定制简历、诊断落地页、SEO体检、整理会议、摸底。只查目录不全装，常驻挑5 | 1 | 3 | 无 | `skills/local-eric-100-skill-catalog/` |
| eric-muse-account-genres | Eric教程第1+3篇落地：31万粉美女号拆解与合规复刻（多角度人物母版锁人、图文分离先首帧后图生视频、氛围律动vs动作迁移分流、4条变现路）+205条6大Muse视频流派选型与母版（活人感POV/卡点变装热舞/不露脸感官/时尚人像/多段剧情/AI UGC带货口播）。触发语：拆美女号、人物母版锁人、图文分离、六大流派、 | 1 | 5 | 无 | `skills/local-eric-muse-account-genres/` |

## Loomi 技能站（59）

| 技能 | 用途标注 | 子技能 | 文本文件 | 许可证 | 目录 |
|---|---|---:|---:|---|---|
| 8bit-pixel-art | Create sparse abstract Instagram/editorial 8-bit pixel artwork from a natural-language brief, or distill an uploaded photo into either a soft-edged coarse-pixel | 1 | 5 | LICENSE | `skills/local-loomi-8bit-pixel-art/` |
| abstract-line-poster | Generate original abstract hand-drawn line posters from any theme, sentence, event, object, article idea, or supplied image. Always use this skill when the user | 1 | 1 | 无 | `skills/local-loomi-abstract-line-poster/` |
| ache-life-to-comic-skill | 把用户持续发送的日常、照片、知识笔记、会议纪要、读书心得和完整长文，整理为可长期续更、按月成册的漫画手帐连载。用于用户提到漫画人生、续更、连载、收进我的书、把今天或照片记下来、制作月册/季度部/年度合辑，或要求沿用既有画风与持续角色时；不用于没有长期保存意图的一次性主题漫画。 | 1 | 47 | LICENSE | `skills/local-loomi-ache-life-to-comic/` |
| baoyu-article-illustrator | Analyzes article structure, identifies positions requiring visual aids, generates illustrations with Type × Style × Palette three-dimension approach. Use when u | 1 | 37 | 无 | `skills/local-loomi-baoyu-article-illustrator/` |
| baoyu-infographic | Generate professional infographics with 21 layout types and 22 visual styles. Analyzes content, recommends layout×style combinations, and generates publication- | 1 | 50 | 无 | `skills/local-loomi-baoyu-dense-infographic/` |
| baoyu-comic | Knowledge comic creator supporting multiple art styles and tones. Creates original educational comics with detailed panel layouts and batch-capable image genera | 1 | 39 | 无 | `skills/local-loomi-baoyu-edu-comics/` |
| baoyu-slide-deck | Generates professional slide deck images from content. Creates outlines with style instructions, then generates individual slide images. Use when user asks to " | 1 | 35 | 无 | `skills/local-loomi-baoyu-reading-slides/` |
| baoyu-xhs-images | Generates infographic image card series with 12 visual styles, 8 layouts, and 3 color palettes. Breaks content into 1-10 cartoon-style image cards optimized for | 1 | 32 | 无 | `skills/local-loomi-baoyu-xiaohongshu-cards/` |
| cinema-dna-21x9x3 | 将故事或人物、场景资产转译为电影感单帧、三联或九镜分镜，并将图片与剧情组织为完整中文视频提示词，重点适配 Seedance 2.5。用于电影静帧、连续故事板、资产空间还原、专业运镜和图文提示词 HTML 交付；只要提示词时不自动生成媒体。 | 2 | 70 | 无 | `skills/local-loomi-cinema-dna-21x9x3/` |
| video-shotcraft | Create cinematic product videos from frontend projects or webpages with Remotion, real page captures, shot cards, the Ink Press template, beat sync and sound de | 1 | 192 | LICENSE | `skills/local-loomi-cinematic-product-promo/` |
| codex-ppt | Generate visually unified image-based PPT/PPTX decks from articles, reports, papers, notes, or outlines. | 1 | 39 | 无 | `skills/local-loomi-codex-ppt/` |
| culture-fragment-poster-engine | Convert fragmented cultural visual materials into traceable asset indexes, visual genes, high-end brand visual systems, poster concepts, image-generation prompt | 1 | 5 | 无 | `skills/local-loomi-culture-fragment-poster-engine/` |
| da-brand-ip | 为个人、企业、公司、品牌、学校、社群及组织创建和复用 IP 形象资产。支持真人转译、原创吉祥物、产品拟人、品牌符号角色与已有 IP 规范化；提供149种初始风格，其中25种优先采用用户实测来源，先选方向和主形象，再交付含服饰特征与5—7色色板的主形象设计卡、三视图、固定5动作6表情总览图三张白底英文资产。保存多品牌角色 | 1 | 174 | LICENSE | `skills/local-loomi-da-brand-ip/` |
| dreamy-motion-editorial | Extract the semantic hero from any casual photo and rebuild it as a premium hazy dreamlike motion-editorial image with large negative space, simplified context, | 1 | 10 | LICENSE | `skills/local-loomi-dreamy-motion-editorial/` |
| editorial-dot-cover | Create deterministic editorial-style cover images with a warm paper-gray background, oversized black slab-serif/Chinese display typography, generous whitespace, | 1 | 4 | 无 | `skills/local-loomi-editorial-dot-cover/` |
| fantasy-minimal-magazine | Create FANTASY-branded 3:4 minimal editorial magazine posters from user-provided images by reading the image, reducing visual information, translating it into a | 1 | 4 | 无 | `skills/local-loomi-fantasy-minimal-magazine/` |
| web-video-presentation | 把一篇文章或口播稿，做成"看起来像视频"的点击驱动 16:9 网页演示，可选合成口播音频。流程：原始文章 → **一次产出**口播稿 + outline 开发计划 → 用户**一次对齐** 5 件事（稿子 / outline / 主题 / 素材 / 开发模式）→ 网页开发（逐章 / 顺序 / 并行）→ 可选音频合成（p | 1 | 95 | 无 | `skills/local-loomi-garden-interactive-web-talk/` |
| algorithmic-art | Creating algorithmic art using p5.js with seeded randomness and interactive parameter exploration. Use this when users request creating art using code, generati | 1 | 4 | LICENSE.txt | `skills/local-loomi-generative-algorithmic-art/` |
| guizang-material-illustration | Generate Guizang-style material illustrations, labeled explanatory visuals, material-styled chart illustrations, and data-first editorial images from articles,  | 1 | 12 | 无 | `skills/local-loomi-guizang-material-illustration/` |
| guizang-social-card-skill | Generate Guizang-style social card image sets, Live Photo motion cards, material-first Live Photo puzzle layouts, triple Live Photo collages, long-video-to-Live | 1 | 32 | LICENSE | `skills/local-loomi-guizang-social-card/` |
| guizang-ppt-skill | 生成横向翻页网页 PPT（单 HTML 文件），含 WebGL 背景、演讲者视图、观众屏同步、讲稿备注、章节幕封、数据大字报、图片网格等模板。提供两种风格：① "电子杂志 × 电子墨水"（衬线 + 流体背景 + 暖色） ② "瑞士国际主义"（无衬线 + 网格点阵 + IKB/柠檬黄/柠檬绿/安全橙高亮）。当用户需要制作 | 1 | 17 | LICENSE | `skills/local-loomi-guizang-web-ppt/` |
| heytea-doodle-poster | Turn an uploaded photo into a HEYTEA-inspired white-space poster with a photographic subject, 4–5 black doodle people, a short Chinese caption and a hand-drawn  | 1 | 2 | 无 | `skills/local-loomi-heytea-doodle-poster/` |
| ian-xiaohei-illustrations | 生成 Ian 风格的中文正文配图。用于用户要求为中文文章、帖子、博客、Notion 文档、工作流文档、方法论、流程、结构、状态、隐喻或观点生成“怪诞”“小黑”“手绘”“正文配图”“文章插图”“配图建议”“shot list”“去标题/改图”等任务；默认使用小黑 IP、纯白手绘、少量红橙蓝批注、简洁清爽但天马行空的视觉风 | 1 | 7 | 无 | `skills/local-loomi-ian-xiaohei-illustrations/` |
| ink-wash-poster | Generate an ink-wash editorial poster prompt and the matching bitmap image from a user's theme, sentence, object, mood, article idea, photo, content brief, poem | 1 | 6 | LICENSE | `skills/local-loomi-ink-wash-poster/` |
| kimi-inspired-poster | Create original Kimi-inspired visual assets through two confirmed branches: (1) posters, covers, launch visuals, social graphics, calendars, and image-generatio | 1 | 30 | LICENSE | `skills/local-loomi-kimi-inspired-poster/` |
| linkpix-scene-image | 根据商品自动生成真实、高质感的商品场景图，适用于家居、美妆、服饰、数码等行业。当用户要求生成商品场景图、使用场景展示图、氛围图、生活方式图（lifestyle）时必须触发。关键词：LinkPix、qhkit、场景图、商品场景、使用场景、氛围图、lifestyle、生活方式图、实景图、家居场景、美妆场景、点击率、转化率。 | 1 | 2 | 无 | `skills/local-loomi-linkpix-scene-image/` |
| logo-generator | Generate professional SVG logos and high-end showcase images. Use when the user wants to: (1) Create a logo or icon for their product/brand, (2) Generate logo d | 1 | 10 | 无 | `skills/local-loomi-logo-generator/` |
| make-photo-stamp-archive | Transform one or more supplied photos into clean direct-splice archival artworks that pair a faithfully preserved photograph with a warm-white paper panel conta | 1 | 6 | LICENSE | `skills/local-loomi-make-photo-stamp-archive/` |
| local-loomi-marketing-growth-skills | 技能包，内含 53 个子技能 | 53 | 687 | LICENSE | `skills/local-loomi-marketing-growth-skills/` |
| migrate-design-system | Use when an app has to move onto a design system that already exists, such as "migrate the app to our design system", "move every screen onto the new components | 1 | 5 | 无 | `skills/local-loomi-migrate-design-system/` |
| gc-minimal-zine-poster-v0-3 | Generate or analyze poetic paper-texture minimal zine posters with large negative space, a small editorial collage or focal element, experimental typography, an | 1 | 8 | LICENSE | `skills/local-loomi-minimal-zine-poster/` |
| canvas-design | Create beautiful visual art in .png and .pdf documents using design philosophy. You should use this skill when the user asks to create a poster, piece of art, d | 1 | 29 | LICENSE.txt | `skills/local-loomi-modern-canvas-design/` |
| mono-color | Generate original one-ink or controlled two-ink editorial images from any theme, sentence, article idea, object, or reference photo. Always use this skill when  | 1 | 37 | LICENSE | `skills/local-loomi-mono-color/` |
| gc-muted-zine-poster-v0-1 | Generate Muted Zine Poster v0.1 poetic paper-poster prompts and the matching generated image. Use when the user gives a theme, sentence, object, mood, article i | 1 | 2 | LICENSE | `skills/local-loomi-muted-zine-poster/` |
| local-loomi-muyang-illustration | 技能包，内含 9 个子技能 | 9 | 26 | 无 | `skills/local-loomi-muyang-illustration/` |
| novel-outline | \| | 1 | 9 | 无 | `skills/local-loomi-novel-outline/` |
| story | 网络小说工具箱主入口。根据用户需求自动路由到对应 skill，并可启动本地 Dashboard。触发方式：/story、$story、/story dashboard、/网文、「我想写小说」「记住我的写作习惯」「打开工作台」「检查更新」。 | 1 | 5 | 无 | `skills/local-loomi-oh-story/` |
| photo-abstract-editorial | Create a clean, vertical editorial artwork that preserves an uploaded photograph as the original image and pairs it with a restrained, photo-derived abstract me | 1 | 6 | LICENSE.md | `skills/local-loomi-photo-abstract-editorial/` |
| photo-to-zine-postcard | Turn a user-provided photograph into a minimal two-sided 2:3 zine-style postcard. Preserve the original photo above, then create a sparse hand-drawn source-spec | 1 | 8 | LICENSE | `skills/local-loomi-photo-to-zine-postcard/` |
| baoyu-diagram | Create professional diagrams with configurable dark/light theme via CSS custom properties. Use this skill whenever the user asks for any kind of technical or co | 1 | 13 | 无 | `skills/local-loomi-professional-architecture-diagram/` |
| reality-restaged | Reinterpret documentary, travel, street, cultural, and human-centered photographs through the distinctive Reality Restaged visual language: radically simplified | 1 | 2 | 无 | `skills/local-loomi-reality-restaged/` |
| regional-culture-poster | Convert Chinese provinces, municipalities, autonomous regions, cities, counties, ancient cities, and cultural regions into restrained contemporary posters led b | 1 | 12 | LICENSE | `skills/local-loomi-regional-culture-poster/` |
| rn-motion-director | Motion-first AI video director for topic-to-video creation. Use when the user gives a theme, idea, article, script, or brief and wants AI to freely create a rea | 1 | 4 | 无 | `skills/local-loomi-rn-motion-director/` |
| scene-to-art-lab | Transform a user-supplied photograph into an original vertical 3:4 art-directed poster using watercolor, pop-art screenprint, expressive painting, ink-wash, rel | 1 | 7 | LICENSE.txt | `skills/local-loomi-scene-to-art-lab/` |
| scenes-gathered-zine-v1-3 | Transform a user-supplied photo into a vertical 3:5 Gathered Scenes Zine poster that anchors truthful photography inside a spacious source-derived abstract illu | 1 | 2 | 无 | `skills/local-loomi-scenes-gathered-zine/` |
| seedance-director | 将任意一句想法（故事、人物、图片、场景、历史事件、电影桥段、广告、旅行、科幻、动作、情感、纪录片）重构为可直接投喂 Seedance 2.5 的 30 秒电影级视频提示词，包含五幕结构、七维分镜、一致性锁定、物理与微表情校正、声音设计。当用户要求写视频提示词、分镜脚本、AI 短剧脚本、Seedance/即梦视频 pro | 1 | 10 | 无 | `skills/local-loomi-seedance-director/` |
| short-drama-director | 【漫剧老李AIGC 全流程Skill · V8.2.0-SLIM 精简套装版】抖音/红果爆款短剧与漫剧的工业化编剧＋视听导演系统（1 总控 + 10 子技能 · 四层纵深）。走通 剧本开发 → 分镜 → 资产提示词 → 打戏 → 投喂稿 → 出稿质检 全链路，产出可直接投喂 Seedance 2.5 / 2.0 的视频 | 1 | 75 | LICENSE | `skills/local-loomi-short-drama-director/` |
| space-multi-design-ppt | 品牌设计风格驱动的幻灯片生成器。将用户内容智能匹配到 62 个顶级品牌设计系统（Apple、Notion、Claude、Stripe、Linear、Tesla 等），拉取真实品牌设计规范（DESIGN.md）后生成像素级还原品牌风格的 HTML 幻灯片，或用 python-pptx 原生构建可编辑 PPTX（制作前会询 | 1 | 8 | 无 | `skills/local-loomi-space-multi-design-ppt/` |
| space-video-script | 视频口播脚本撰写，两大特色——(1) 去 AI 味，把书面/AI 腔改成能念出口的真人口语；(2) 把模糊想法逼成一份精确到秒的分镜脚本（每个镜头讲什么、怎么呈现、停多久、怎么切）。当用户说「写口播脚本」「这段太 AI 了改成人话」「口播稿」「分镜脚本」「精确到秒」「script」「改成能念的」时触发。输入可以是选题正 | 1 | 1 | 无 | `skills/local-loomi-space-video-script/` |
| street-photo-illustration | Transform people in uploaded street, travel, lifestyle, casual, or commercial-space photos into clean BLACK INK or colorful editorial-chibi illustrations while  | 1 | 6 | 无 | `skills/local-loomi-street-photo-illustration/` |
| surreal-pop-collage | 把照片变成超现实波普拼贴画(surreal pop collage)——照片去色保留为"现实锚"，背景替换为巨大平涂色形，全图只有一个"不可能的巨物"。当用户想要超现实拼贴、现实超现实化、小红书/抖音超现实海报、黑白照片+平涂色块的梦境感图片，或要把风景/人物/城市照做成超现实艺术时使用。 | 1 | 4 | LICENSE | `skills/local-loomi-surreal-pop-collage/` |
| taxue-creative-style | 踏雪影像风格引擎。四种能力：①按开放风格库出图（笔意水墨、留白海报、城市建筑、治愈插画、东方古典、氛围实验、写实摄影、概念海报、照片转艺术，以及独立语法：剪纸纸艺、皮影偶戏、釉面器物、纸本档案、美术片媒介；金融隐喻走 F8-V8 或纪念碑参考模板）②优化任意已有提示词（七维诊断打分+修复+注入踏雪DNA）③元提示词创作 | 1 | 58 | LICENSE | `skills/local-loomi-taxue-creative-style/` |
| taxue-halftone | 半调海报：用限墨+网点把任意主题做成有结构、有质感、可复用的艺术封面。支持多种印刷语言（半调/孔版/双色/木刻/蓝晒/蓝染/复印机、1-bit 剪影、撕纸拼贴），按风格给出一致又有特色的封面。六项不变式出图前先定：纸色、墨色角色、叠印方式、印刷机制、主体走向、字图音量。触发词：半调海报、艺术封面、网点、孔版、双色、Ri | 1 | 63 | LICENSE | `skills/local-loomi-taxue-halftone/` |
| travel-memory-sticker-card | Transform a user-uploaded photograph into one horizontal collectible memory card with a large quiet editorial illustration, six integrated journaling-sticker mo | 1 | 4 | LICENSE | `skills/local-loomi-travel-memory-sticker-card/` |
| vane-xhs-design | 根据用户文字、图片或主题制作小红书图文封面和正文配图，并按用户选择调用已收录的视觉风格；目前包含手帐拼贴风、极简产品风和撞色大字风。适用于规划、生成和修改小红书图文，不负责发布。 | 1 | 13 | 无 | `skills/local-loomi-vane-xhs-design/` |
| vox-director | Turn ONE topic into a finished Vox-style paper-collage explainer / ad video, end to end on the Atlas Cloud API + local ffmpeg — script, collage keyframes, motio | 1 | 40 | LICENSE | `skills/local-loomi-vox-director/` |
| humanizer | \| | 1 | 5 | LICENSE | `skills/local-loomi-wikipedia-deai-humanizer/` |
| xxd-panel-028 | XXD Panel 028｜Isometric Micro-Landscape: places the subject of a photo into a refined minimal isometric miniature on paper, like a small model or architectural  | 1 | 25 | LICENSE | `skills/local-loomi-xxd-panel-028/` |
| yingzao | Transform real Chinese architecture and place-based cultural photos into art-directed editorial posters, integrated multi-photo scenes, and optional source comp | 1 | 32 | 无 | `skills/local-loomi-yingzao/` |

## Muse 视频（7）

| 技能 | 用途标注 | 子技能 | 文本文件 | 许可证 | 目录 |
|---|---|---:|---:|---|---|
| animated_short_film | Skill dựng phim hoạt hình ngắn từ đầu đến cuối trên Muse AI: thu thập yêu cầu (thời lượng, ngôn ngữ, tỷ lệ khung hình), vẽ character sheets, chốt kịch bản story | 1 | 21 | LICENSE | `skills/local-muse-animated-short-film/` |
| muse-daily-video-prompts | 每天为 Muse 视频生成写一条不重复的中文提示词（跳舞、日常Vlog等），沿用“中文提示词（10.00秒）+人物/道具/场景/光线/机位/分镜/风格/音频/参数/负面提示词”结构，并记录历史防止重复。用户要 Muse 视频提示词、每日视频创意、出今日视频，或日常 routine 触发时使用。 | 1 | 9 | 无 | `skills/local-muse-daily-video-prompts/` |
| muse-video-prompt-skill | Prompt engineering workflow skill for Muse built-in video generation (Muse Video): six-part prompt templates → generation → multi-segment stitching → frame veri | 1 | 14 | LICENSE | `skills/local-muse-video-prompt-skill/` |
| muse-video-replica | 把一条参考短视频拆成可直接进 Meta Muse Video 复刻的提示词包，并在成片跑偏时做定向返工。当用户给出参考视频、说「用 Muse 复刻 / 做同款 / 拆成 Muse 提示词 / 复刻出来不像 / muse-video-replica」时使用。触发语：muse-video-replica、Jasper复刻版 | 1 | 6 | LICENSE | `skills/local-muse-video-replica/` |
| local-muse-video-replication | Muse 视频 1比1复刻 | 1 | 12 | 无 | `skills/local-muse-video-replication/` |
| muse-video | When the user asks to 策划/构思/设计/写脚本/画分镜 for a video project — e.g. '帮我策划一个广告创意' '这个产品演示视频怎么拍' '帮我写科幻短片的分镜脚本' '给我这个品牌TVC的美术方向'。Not for actual video rendering/comp | 1 | 114 | LICENSE | `skills/local-muse-video-skill/` |
| local-muse-wechat-bot | Muse WeChat Bot | 1 | 2 | 无 | `skills/local-muse-wechat-bot/` |

## Nana 剧作（2）

| 技能 | 用途标注 | 子技能 | 文本文件 | 许可证 | 目录 |
|---|---|---:|---:|---|---|
| nana-screenplay-writing | \| | 1 | 1 | 无 | `skills/local-nana-screenplay-writing/` |
| nana-story-outline | \| | 1 | 1 | 无 | `skills/local-nana-story-outline/` |

## Vane（5）

| 技能 | 用途标注 | 子技能 | 文本文件 | 许可证 | 目录 |
|---|---|---:|---:|---|---|
| vane-book-cinema | 将指定书籍的主题、情节、人物或意象转化为电影感海报；适用于为小说、纪实作品或非虚构书籍制作单张或系列海报、视觉方案和生图提示词。以书籍内容为依据，与为原创影片或其他非书籍主题设计海报的任务区分。 | 1 | 3 | 无 | `skills/local-vane-book-cinema/` |
| vane-cinematic-poster | 设计电影、短片和虚构影片海报，提供 36 种可选择的构图与文字排版，可依据影片内容、素材和参考图推荐版式、编写生图提示词或生成海报。适用于电影海报、影片主视觉、电影节海报及其改版；不用于普通社媒封面或与电影无关的宣传图。 | 1 | 4 | 无 | `skills/local-vane-cinematic-poster/` |
| vane-pet-new-year-portrait | 当用户想用宠物照片制作春节、新年或生肖主题写真时，依据正面照及可选多角度参考图逐张生成一套独立写真；支持九宫格预览和按已选预览逐张生成。 | 1 | 4 | 无 | `skills/local-vane-pet-new-year-portrait/` |
| vane-portrait-gif-stickers | Turn an authorized photo or existing character into a consistent character and genuinely animated GIF sticker packs in selectable styles, from Q版、真人实拍、像素到水墨. Us | 1 | 9 | 无 | `skills/local-vane-portrait-gif-stickers/` |
| wechat-red-packet-cover | 制作微信静态红包封面：根据文字或参考图逐张生成封面，确认原图后制作红包模拟预览，再导出上传图片。适用于微信红包封面设计、修改与效果预览。 | 1 | 5 | LICENSE | `skills/local-vane-wechat-red-packet-cover/` |

## 相近版本标注

- `local-muse-video-replica` 与 `local-muse-video-replication`：同源同法，后者带团播/PK 母版与锁定规范，日常以 replication 为准，replica 作对照。
- `local-voice-clone-tts` 与 `local-voicestudio-voice-clone`：两套声音克隆路线，保留两者。
- `local-dasheng-video-remake-1to1` 与 `local-dasheng-viral-video-remake`：1:1 复刻与爆款复刻两个版本，保留两者。
