# 组件卡 11–17｜选择、活动与卡片

「组件设计 Prompt 库」的第 11–17 张卡全文。索引、主题变量默认值与封面通则见 [component-prompts.md](component-prompts.md)；投喂前把 `{主色}` 等变量换成项目主题值（单组件模式用主文件默认值）。

## 11 积分签到 Check-in
**定义**：每日签到领积分/券。
**设计要点**：7 天日历式签到；连续签到加成；积分商城入口；大按钮"立即签到"。
**UI 生成提示词**：
```
Mobile points check-in page, 9:19.5, Chinese UI.
Top card: "我的积分 1,280" big bold, button "兑换好礼".
7-day calendar row: past days gold checkmarks, today pulsing {主色} circle "今日", future gray.
Streak banner: "已连续签到 5 天，再签 2 天得 50 积分".
Big {主色} button "立即签到".
Below: 2-column grid of redeemable coupons (租房券 50元 / 保洁券).
Festive but clean, {背景色} background.
```
**黏土风封面**：卡片 A；标题 `💥设计赏析｜积分签到`

## 12 性别/偏好选择 Preference Select [实测：用户 8 张截图之 4 张性别选择封面]
**定义**：单选偏好页（如合租性别偏好、身份选择）。
**设计要点（8 版式全收录）**：
- A 横排大卡：左插画人物 + 右英文（Boy/Girl）+ 右下角黑圆角性别角标（男/女），选中整卡变黄底
- B MALE/FEMALE 竖卡：英文小字 + 头像，选中黄底 + 底部黑对勾圆点，未选中灰
- C 线稿头像卡：选中蓝色描边（我是男生/我是女生）
- D 圆形头像：选中项名字变蓝字
- E 灰调圆头像（侧脸）+ 粉渐变"下一步"CTA
- F 极简线条头像：近乎空白，线稿即内容
- G 吉祥物版：绿渐变底 + 圆形吉祥物 + 花名（甜酷GIRL/奇迹BOY），黑胶囊箭头按钮
- H STEP 步骤版：顶部"STEP 1"进度条 + chibi 大头照 + 绿色取景框（选中态），花名（辣妹Girl/酷盖Boy）
- 通用：顶部返回 + 步骤指示（2/4、跳过）；底部"下一步"大按钮，未选置灰
**UI 生成提示词**：
```
Mobile gender/preference selection page, 9:19.5, Chinese UI.
Show 2 variants side by side:
Variant 1 (horizontal cards): title "你的性别是？", two wide cards: left cartoon character illustration, right English word "Boy"/"Girl", small black rounded tag bottom-right "男"/"女". Selected card: full yellow #FFD400 background.
Variant 2 (STEP style): top "STEP 1" with progress bar, title "请选择你的性别", two chibi avatar portraits, selected one framed by green corner brackets + nickname below "辣妹Girl", bottom-right black pill button "下一步".
Clean white background, playful but tidy.
```
**黏土风封面**：黑底 + 白字"设计参考-" + 黄字"性别选择" + 下方双手机截图拼贴；标题 `💥设计参考｜性别选择`

## 13 集卡 Card Collection [实测：用户 8 张截图之 4 张集卡封面，支付宝集福卡式]
**定义**：活动集卡页（集齐兑换奖励）。
**设计要点（真实结构复刻）**：
- 顶部：IP 联名大标题（左返回）+ 右上"探福卡"文字入口
- 三个 pill 快捷入口：好友福榜 / 福气乐园 / 交换福卡
- 集卡奖励行："集齐主题全套福卡 有机会得礼品之一" + 奖品缩略图（3 个，带标签）
- 中央大卡：IP 主视觉大图；未获得态中央白字"未获得"；"稀有"渐变角标；下方小字"稀有卡不支持赠送/交换"
- CTA：奶黄渐变大圆角按钮"去集卡" / "找亲友要一张"
- 底部卡册：5 张小卡横滑 + 名称，稀有卡带角标
- 主题换肤：整套按 IP 换主题色（深蓝/紫/金红/浅蓝），结构不变
- 变体（兑红包版）：大标题"集卡兑红包 天天换好礼!!" + 卡片横排 + "奖品兑换区" + "我的奖品 >"入口
**UI 生成提示词**：
```
Mobile card-collection event page, 9:19.5, Chinese UI, festive.
Top: back arrow + IP co-brand title "XX联名" center + "探福卡" text button top-right.
Row of 3 pill buttons: "好友福榜" / "福气乐园" / "交换福卡".
Reward strip: "集齐主题全套福卡 有机会得礼品之一" + 3 prize thumbnails with labels.
Center: one large vertical card with original IP-style illustration (cute mascot scene), white text "未获得" overlaid, gradient "稀有" badge top-right, small note "稀有卡不支持赠送/交换" below.
Big cream-yellow gradient CTA button "去集卡".
Bottom: horizontal scroll of 5 mini cards with names below, rare ones badged.
Theme color {主题色} background with subtle pattern, sparkles.
All illustrations original, do not copy any existing IP characters.
```
**黏土风封面**：黑底 + 白字"设计赏析-" + 黄字"集卡" + 下方双手机截图拼贴；标题 `💥设计赏析｜集卡`

## 14 控件·天气/时间 Widget
**定义**：小组件（天气、时钟、倒计时）。
**设计要点**：圆角胶囊/方形；大数字+小图标；深色/浅色两版。
**UI 生成提示词**：
```
App widget design sheet, 9:19.5 canvas, Chinese UI.
Show 6 widgets in 2x3 grid on {背景色}:
1. Weather pill: sun icon + "28° 晴" + city.
2. Clock widget: big digital time "09:41" + date below.
3. Countdown card: "距看房还有 02:14:33" with progress ring in {主色}.
4. Mini calendar strip with today highlighted {主色}.
Dark-mode variants of 1 and 3 below (dark cards, white text).
Rounded {圆角}, soft shadows, clean.
```
**黏土风封面**：卡片 A；标题 `💥设计赏析｜天气控件`

## 15 付费订阅 Paywall [实测：用户 8 张截图之 4 张付费订阅封面]
**定义**：会员订阅页（付费墙）。
**通用骨架（9 屏验证）**：左上关闭 X → 主视觉（照片拼贴/吉祥物/大字标题三选一）→ 标题 + slogan → 权益列表 → 价格选项（2-3 档）→ 大 CTA → 底部小字（自动续费/条款/恢复购买）。
**设计要点（9 版式全收录）**：
- A 权益列表式：深色底，权益行（图标+标题+描述+右箭头），底部渐变大按钮"解锁全部功能"
- B 价格卡式：照片拼贴主视觉 + "XX Pro"渐变字；价格选项（连续包年/连续包月），选中绿描边 + "首充优惠"角标；渐变"立即订阅"；续费小字
- C 促销式：大标题 + 产品截图 +"新用户专享"角标；价格卡（1分钱体验/年度会员）；支付方式行；倒计时"限时活动"；金渐变"立即抢"
- D 三档+对比式：照片拼贴 + 评分星；Pro/Ultra 切换 pill；Benefits 对勾列表 + "Benefits Comparison >"；三档价格卡（选中金描边）；"CONTINUE"大按钮
- E 吉祥物式：渐变色吉祥物主视觉；"解锁无限访问 Pro"；绿对勾权益；价格选项（包年选中绿描边 + "立省 81%"角标）
- F 双档切换式：Premium/Premium+ 切换 pill；"Best value"角标价格卡（选中绿描边+对勾）
- G 写真促销式："免费写真集"荧光黄大字；emoji 开头权益列表；价格删除线对比；"SALE"角标；黄绿渐变"立即订阅"
- H 涂鸦式：涂鸦风标题 + 插画卡片；三档价格（Week/Month/3 Months)；"Start 3 days free trial"大按钮
- I 价格档位卡式 [实测：sample-25 右屏]：三卡横排等宽，价格大字＋副文案（Coins/折算单价），选中金色描边＋微抬起；顶部配 Pro/Ultra 档位小切换 pill；档位间用"Best value"角标引导最贵档
- 促销三件套（至少用一件）：角标（首充优惠/立省81%/SALE/Best value）、倒计时、删除线原价
**UI 生成提示词**：
```
Mobile subscription paywall, 9:19.5, Chinese UI, dark premium style.
Top-left close "x".
Hero: photo collage (3 tilted photos) + big gradient title "XX Pro" + slogan "AI美颜、专属滤镜，全能的修图工具".
Benefits list with green checkmarks: 3 rows.
Pricing: 2 selectable rows — "连续包年 118元 仅0.32元/天" with "7天免费" tag, "连续包月 9元 15元" with "首充优惠" badge; selected row green border.
Big green-purple gradient button "立即订阅", tiny gray text "到期后会自动以15元/月开通续费，可随时取消".
Bottom: 使用条款 | 隐私政策 | 恢复购买.
Show ALSO a second variant: mascot hero (gradient cat mascot) + "解锁无限访问 Pro" + 3 green-check benefits + yearly/monthly options with "立省 81%" badge.
```
**黏土风封面**：黑底 + 白字"设计赏析-" + 黄字"付费订阅" + 下方双手机截图拼贴；标题 `💥设计赏析｜付费订阅`

## 16 引导页 Onboarding Coach Mark
**定义**：新功能/新页面的分步讲解浮层。
**设计要点**：全屏深色遮罩（60% 黑）；被讲解元素高亮（周围压暗）；气泡 tooltip 指向它（蓝底白字或黄底黑字）；一句口语化讲解 + 进度（"下一步 1/2"）；红色胶囊主按钮 + 描边"跳过"；每步只讲一件事；配吉祥物。
**UI 生成提示词**：
```
Mobile onboarding coach mark, 9:19.5, Chinese UI.
Background: app page dimmed with 60% black overlay, one white card highlighted (spotlight, no dim).
Speech-bubble tooltip pointing at the card: blue background white text "欢迎来到您的专属领地！这是您的身份标识～".
Bubble bottom row: text button "跳过引导" + red pill "下一步 1/2".
Cute pink cloud mascot peeking from bubble corner.
Show 3-step sequence as 3 phone frames: step 1/3, 2/3, 3/3 with progress.
Playful, clear, one concept per step.
```
**黏土风封面**：黑底 + 白色大字"引导页" + 白色短横线 + 右上斜体英文 "Introduction page'" + 下方手机截图；标题 `💥设计参考｜引导页`

## 17 卡片设计 Card Design [实测：用户 7 张截图之 4 张卡片设计封面 + 3 张第二批]
**定义**：身份/人设/年度报告/营销类展示卡（MBTI、年度关键词、崽崽档案、简历、认证、商品、游戏）。
**通用骨架（15 屏验证）**：挂牌/档案式卡片（顶部挂绳/印章/条形码）→ 大字关键词 → 吉祥物/立绘 → 属性条/数据行 → 一句描述 → CTA。
**设计要点（15 版式全收录）**：
- A 星空加载：粉紫渐变底 + 星轨插画 + "正在聆听星星的指引"，仪式感加载页
- B MBTI 挂牌：粉色挂绳卡 + 条形码 + 印章；大字"INFP"；吉祥物 + 气泡"别害怕，我会给你加油~"；属性条（活力/感性Max/好奇Good)；黑 CTA"让我们一起开始吧"
- C 崽崽档案：紫底档案卡；吉祥物；toast"已展示在主页，火花豆+20"；信息行（生日/年级/能力值/崽ID)；"去做任务得装扮"；底部"晒晒我家崽崽"+"晒一晒"
- D 年度关键词：紫底；"佛系观察员"大黑字；3D 吉祥物；数据行（写评总数/被浏览数/写总字数）；"分享给好友/发布作品"双按钮
- E 职场 MBTI：绿底；"ENFJ 天生主角 天选C位，自带光芒"；吉祥物；2x2 数据卡（E-外向/热情洋溢…配具体数字）；"分享/保存图片/开启礼包"
- F 闲鱼简历：绿黑撞色；"要帮忙来找我"+"随时准备为您服务"；昵称 + "神秘人"标签；个人介绍；黄按钮"+我的副业"；"本人承诺真实"小字
- G 挂牌档案：蓝底；挂绳挂牌"ISTJ 守卫者"；吉祥物；"{ ISTJ-A 物流师 }"；"ISTJ的优点"描述；百分比（50%/76%/50%)；黑"返回"
- H ID CARD：顶部"ID CARD"英文；人物立绘；信息行（性别/年龄/日常喜好/特质）；黑"生成我的专属聊天人设"
- I 认证卡：蓝"主播认证" + 麦克风 3D，"完成主播认证，才可参与主播评级，解锁主播任务"，"去认证"；紫"歌手认证" + 唱片
- J 商品挂牌：吊牌形（孔+绳子），商品图，"OPPO A5"，✓IP69满级防水/✓6500mAh大电池/✓360°抗摔，大字"至高优惠309.85元"
- K 社交挂牌：吊牌形，"朝阳区钉子户"+"我的标签"，蓝怪兽吉祥物，"我/待邀请"头像位
- L 会员卡：蓝"优酷会员专区"，黄六边形心 3D，"咕咕卡"大字；粉红版"情人节限定"+"爱de咕咕卡"，爱心 3D
- M 表情包卡：浅色方卡（青/紫/黄/粉/蓝），"小酷坛子 轻酸不辣，张力拉满"+"添加"，吉祥物表情（已添加态变灰）
- N 课程卡：绿"萌芽期"，✓课程大纲/✓适合对象/✓学习目标，积木插画；黄"Level1"，橙✓，猴子插画，"共104节英语体系课"
- O 游戏卡：深色大图，"呆鸭杀 嘎嘎嘎，真心换真心"+"进入专区"；"桌球 展示一杆到底的实力"+"立即开玩"；"狼人杀 发言推理等你来聊"；"大富翁 完成小目标靠运气可以吗"
- 关键词公式：大字身份词（佛系观察员/天生主角/守卫者）+ 英文代码（INFP/ENFJ/ISTJ) + 具体数据（2%/1614个/3天）= 真实感
- 挂牌公式：吊牌孔+绳子 + 商品/人设 + 大字价格/身份 = 真实感
**UI 生成提示词**：
```
Mobile identity card design, 9:19.5, Chinese UI.
Show 3 variants side by side:
Variant 1 (MBTI badge): pink lanyard card with barcode + round stamp, huge letters "INFP", cute mascot, speech bubble "别害怕，我会给你加油~", attribute bars （活力/感性 Max/好奇 Good), one-line description, black CTA button "让我们一起开始吧".
Variant 2 (product hangtag): white hangtag with hole + string, phone image, "OPPO A5", checkmarks IP69满级防水/6500mAh大电池/360°抗摔， huge "至高优惠309.85元".
Variant 3 (game card): dark blue card with duck detective illustration in hat, "呆鸭杀" huge + "嘎嘎嘎，真心换真心", blue CTA "进入专区".
All text/characters original. Playful, collectible-card feel.
```
**黏土风封面**：黑底 + 白字"设计赏析-" + 黄字"卡片设计" + 卡片矩阵拼贴；标题 `💥设计赏析｜卡片设计`
