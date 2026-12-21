# 组件卡 32–41｜报告、身份、问答与等待

「组件设计 Prompt 库」的第 32–41 张卡全文。索引、主题变量默认值与封面通则见 [component-prompts.md](component-prompts.md)；投喂前把 `{主色}` 等变量换成项目主题值（单组件模式用主文件默认值）。

## 32 年度报告页 Annual Report Poster [实测：sample-36 右屏年度关键词海报、sample-37 左屏 MBTI 年度报告]
**定义**：年度关键词/年度账单式竖版分享海报，大字关键词＋中央 3D 角色＋数据统计＋分享/保存 CTA。
**通用骨架**：顶部年份/标题 → 超大关键词排印 → 中央角色形象 → 数据卡片行（3-4 格）→ 底部双按钮（分享给好友/保存图片）。
**设计要点**：
- 关键词字号 ≥48pt，占屏宽 80%，可配描边或渐变字
- 数据卡：年度关键词解读 + 2-3 个趣味数据（年度之最/坚持天数）
- 背景用梦幻渐变（紫/粉）或品牌色，角色居中
- 按钮：分享（主按钮）+ 保存图片（次按钮），并排或上下
**UI 生成提示词**：
```
Mobile annual report poster page, 9:19.5, Chinese UI, clay style.
Vertical poster: top "2026 年度关键词", huge typography "佛系观察员" 48pt+, center 3D clay character, 3 data cards (年度坚持 128 天 / 最常使用功能 / 年度之最), dreamy purple gradient bg.
Bottom: "分享给好友" primary + "保存图片" secondary buttons.
```
**黏土风封面**：黑底 + 白字"设计赏析-" + 黄字"年度报告页"；标题 `💥设计赏析｜年度报告页`

## 33 角色身份卡 Character Identity Card [实测：sample-35 右屏 AI 伙伴卡、sample-38 挂牌身份卡/ID CARD 人设卡]
**定义**：AI 伙伴/人格/聊天人设的展示卡：角色形象＋名称徽章＋属性进度条＋一句话介绍＋行动按钮。
**通用骨架**：角色形象（挂牌/证件式）→ 名称＋MBTI/徽章 → 属性条（活力/感性/好奇 + 评级词）→ 一句话介绍 → 行动按钮。
**设计要点**：
- 挂牌式：吊绳＋卡片，优点标签＋百分比属性
- ID CARD 式：二次元立绘＋性别年龄＋喜好/特质 chips
- 属性条用评级词（Max/Good）而非纯数字，更有性格感
- 底部 CTA："让我们一起开始吧"/"生成专属人设"
**UI 生成提示词**：
```
Mobile character identity card, 9:19.5, Chinese UI, clay style.
ID card layout: 3D clay character avatar with lanyard, name "星尘" + INFP badge, 3 attribute bars (活力 Max / 感性 Good / 好奇 Max), one-line intro, bottom "生成专属人设" button.
Stamp/badge decorations, pastel bg.
```
**黏土风封面**：黑底 + 白字"设计赏析-" + 黄字"角色身份卡"；标题 `💥设计赏析｜角色身份卡`

## 34 问答式偏好收集 Quiz Preference Onboarding [实测：sample-29 左屏心情/口味/酒量三连问]
**定义**：一问一答收集用户偏好的 onboarding：对话气泡问题卡＋emoji 选项 chips，多步推进。区别于展示式引导页（16）。
**通用骨架**：顶部步骤进度（STEP N/圆点）→ 对话气泡问题卡 → emoji＋文字选项 pill → 底部双按钮（随机一下/下一步）。
**设计要点**：
- 问题用聊天气泡口吻（"今天心情如何？"），选项带 emoji
- 选项 pill：选中黑底反白 / 品牌色填充＋加粗，不只靠颜色
- 每屏只问 1 题，3-5 题为宜；最后一题后给"生成中"过渡
- 底部常配"随机一下"（跳过式趣味按钮）＋"下一步/今日特调"
- B 辟谣问答式 [实测：sample-86 每日谣言粉碎机]：健康科普场景的"对/不对"二选一问答卡。绿色"对（有科学依据）"/紫色"不对（没有科学依据）"双按钮，答后展开科学依据＋话题标签
**UI 生成提示词**：
```
Mobile quiz-style preference onboarding, 9:19.5, Chinese UI, clay style.
Chat bubble question card "今晚想喝点什么？", emoji option pills (🍺 啤酒 / 🍷 红酒 / 🥤 气泡水), selected black bg white text.
Top STEP 2 dots, bottom "随机一下" ghost + "今日特调" primary buttons.
```
**黏土风封面**：黑底 + 白字"设计赏析-" + 黄字"问答式偏好收集"；标题 `💥设计赏析｜问答式偏好收集`

## 35 AI 生成等待态 AIGC Loading State [实测：sample-35 左屏灵魂伴侣画像生成中]
**定义**：AI 生成中的情绪安抚占位态。区别于空状态（30）：后者覆盖无数据/出错，前者是"正在生成中"。
**通用骨架**：氛围插画（星云/渐变）→ 拟人化文案（2-3 句轮播）→ 进度暗示（百分比/步骤）→ 可选"先去逛逛"出口。
**设计要点**：
- 文案拟人化："正在聆听星星的指引""灵魂的频率正在共振…"
- 插画用紫色星云/梦幻渐变，配缓慢呼吸动效
- 给进度感：百分比或"正在绘制第 2 步"，避免用户以为卡死
- 超过 10 秒的生成必须给"后台生成，好了通知你"出口
**UI 生成提示词**：
```
Mobile AI generating loading state, 9:19.5, Chinese UI, clay style.
Purple nebula gradient illustration with breathing animation, poetic copy "正在聆听星星的指引…", step hint "正在绘制第 2/3 步", small "好了通知我" ghost button.
```
**黏土风封面**：黑底 + 白字"设计赏析-" + 黄字"AI 生成等待态"；标题 `💥设计赏析｜AI 生成等待态`

## 36 主题键盘 Keyboard Skin [实测：sample-4 黏土风输入法键盘，Skill 视觉 DNA 源头图]
**定义**：整套输入法键盘皮肤（九宫格/26键），含配色体系＋装饰键＋顶部工具栏。
**通用骨架**：顶部工具栏（剪贴板/颜文字/设置图标）→ 字母区（黏土质感按键＋彩色字母贴纸）→ 底部行（中英切换/空格/回车＋装饰键）。
**设计要点**：
- 按键：黏土质感底＋粗描边，字母用彩色贴纸风
- 装饰键：骷髅/救生圈等 IP 键，强化主题记忆点
- 九宫格与 26 键两套布局，候选词栏风格统一
- 深色/浅色两版，夜间模式自动切换
**UI 生成提示词**：
```
Mobile keyboard skin, 9:19.5, Chinese UI, clay style.
QWERTY layout: orange-yellow clay keys with thick outline, colorful letter stickers, skull lifebuoy deco keys, top toolbar (clipboard/emoji/settings), candidate bar in matching style.
```
**黏土风封面**：黑底 + 白字"设计赏析-" + 黄字"主题键盘"；标题 `💥设计赏析｜主题键盘`

## 37 步骤进度条 Step Progress Bar [实测：sample-16 左上 2/4、sample-19 顶部 STEP 1、sample-17 顶部圆点]
**定义**：多步骤流程（注册/引导/表单填写）顶部的步骤位置指示器。
**通用骨架**：步骤标识（STEP N / 圆点序列 / 细进度条）＋ 当前步骤高亮 ＋ 常配"跳过/下一步"。
**设计要点**：
- 三种形态：细线形进度条 / "STEP N"英文标签 / 圆点序列 ○●●
- 已完成段用品牌色填充，未完成灰色；当前步骤可加脉冲动效
- 步骤 ≤5 步为宜，超过用"第 2/8 步"数字式
- 返回上一步不清空已填内容（配一句"已保存"提示更佳）
**UI 生成提示词**：
```
Mobile step progress bar, 9:19.5, Chinese UI, clay style.
Top: "STEP 2" label + thin progress bar (brand yellow filled 2/4, rest gray), dot sequence alternative.
Paired with "跳过" top-right and "下一步" bottom button.
```
**黏土风封面**：黑底 + 白字"设计赏析-" + 黄字"步骤进度条"；标题 `💥设计赏析｜步骤进度条`

## 38 翻牌抽奖 Flip Card Lottery [实测：sample-22 左屏集卡兑红包翻牌区]
**定义**：营销/集卡活动中点击卡片翻转揭示奖励的抽奖交互。区别于集卡（13）：集卡是收集展示，翻牌是"抽"的动作。
**通用骨架**：标题＋剩余次数 → 卡片矩阵（横排 4-5 张，背面统一）→ 点击翻转 reveal → 奖品兑换区 → 中奖名单跑马灯。
**设计要点**：
- 卡背统一花纹，翻转用 3D flip 动效＋音效感
- 奖品兑换区："集齐必得"进度文案＋兑换按钮
- 中奖名单用跑马灯（组件 08）增强氛围
- 次数用完给"去集卡/分享得次数"出口，不留死路
**UI 生成提示词**：
```
Mobile flip card lottery, 9:19.5, Chinese UI, clay style.
4 cards in a row (uniform patterned backs), tap to 3D flip reveal prize, "剩余 2 次" counter on top.
Below: prize exchange zone + winner marquee. Festive red-gold palette.
```
**黏土风封面**：黑底 + 白字"设计赏析-" + 黄字"翻牌抽奖"；标题 `💥设计赏析｜翻牌抽奖`

## 39 支付方式选择器 Payment Method Selector [实测：sample-25 左屏底部支付方式行]
**定义**：收银台/订阅页底部选择支付渠道的单选行。
**通用骨架**：渠道行（图标＋渠道名＋单选圆点）× N → 常与价格档、倒计时、"立即抢"按钮同屏。
**设计要点**：
- 整行可点，选中态：圆点品牌色实心＋行背景微 tint，不只靠圆点
- 渠道图标用官方色（支付宝蓝/微信绿），不魔改
- 默认选中上次使用的渠道，减少一步操作
- 组合优惠时行内可加"减 ¥5"小标签
**UI 生成提示词**：
```
Mobile payment method selector, 9:19.5, Chinese UI, clay style.
Rows: 支付宝 (blue icon) / 微信支付 (green icon) / 银行卡, each full-row tappable, selected shows filled radio + tinted row bg.
Above: price tier + countdown, below "立即抢" button.
```
**黏土风封面**：黑底 + 白字"设计赏析-" + 黄字"支付方式选择器"；标题 `💥设计赏析｜支付方式选择器`

## 40 漂浮卡片堆 Floating Card Cluster [实测：sample-28 左屏 Miley AI 卡片堆，版式变体]
**定义**：多张功能卡片以不同角度倾斜、错落漂浮的展示布局（常用于落地/介绍屏）。区别于卡片设计（17）：后者是单卡版式，这是多卡空间布局。
**通用骨架**：背景柔光 → 3-5 张卡片 5–15° 旋转错落 → 主标题＋CTA → 可配 page dots。
**设计要点**：
- 卡片旋转角度 5–15°，大小错落，前后有遮挡关系
- 入场用 stagger 上浮动效，每张延迟 0.1s
- 卡片内容：功能亮点（心情/记账/习惯/步数），图标＋一句话
- 背景粉色柔光/渐变，突出漂浮感
**UI 生成提示词**：
```
Mobile floating card cluster intro screen, 9:19.5, Chinese UI, clay style.
4 feature cards tilted 5-15° overlapping on pink glow bg, staggered float-in animation.
Headline + "开始使用" button below, page dots optional.
```
**黏土风封面**：黑底 + 白字"设计赏析-" + 黄字"漂浮卡片堆"；标题 `💥设计赏析｜漂浮卡片堆`

## 41 服务者简历页 Provider Resume Page [实测：sample-37 右屏闲鱼服务者简历]
**定义**：他人/服务者视角的主页（非"我"的主页）：角色形象＋口号＋身份徽章＋技能标签＋服务 CTA。区别于个人主页（10）：后者是用户自己的设置型主页。
**通用骨架**：角色形象＋"要帮忙来找我"口号 → 身份徽章/印章（本人承诺真实）→ 技能标签 → 服务案例/评价 → 黄色行动按钮（+我的副业/立即预约）。
**设计要点**：
- 顶部口号要口语化（"要帮忙来找我"），拉近距离
- 印章式信任元素："本人承诺真实"/实名认证徽章
- 技能标签用 chips，一屏 4-8 个
- CTA 用高饱和黄色按钮，区别于普通主页
**UI 生成提示词**：
```
Mobile provider resume page, 9:19.5, Chinese UI, clay style.
Top: monster character + slogan "要帮忙来找我", "本人承诺真实" stamp badge, skill chips row, reviews snippet.
Bottom yellow "+我的副业" CTA button.
```
**黏土风封面**：黑底 + 白字"设计赏析-" + 黄字"服务者简历页"；标题 `💥设计赏析｜服务者简历页`
