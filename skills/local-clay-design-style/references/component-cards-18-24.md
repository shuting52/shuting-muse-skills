# 组件卡 18–24｜发布、认证、榜单与营销

「组件设计 Prompt 库」的第 18–24 张卡全文。索引、主题变量默认值与封面通则见 [component-prompts.md](component-prompts.md)；投喂前把 `{主色}` 等变量换成项目主题值（单组件模式用主文件默认值）。

## 18 发布页 Publish Page [实测：用户 8 张截图之 4 张发布页封面]
**定义**：内容发布编辑页（笔记/动态/作品）。
**通用骨架（8 屏验证）**：顶部栏（取消/X + 标题 + 保存/发布）→ 媒体区（上传框/已选图/滤镜）→ 标题输入 → 正文输入 → 插入行（商户/地点/话题/物品）→ 关联行（话题#/商户/圈子）→ 可见范围 → 发布按钮。
**设计要点（8 版式全收录）**：
- A 笔记Tab式：顶部"记录一下/写游记/去提问"Tab（黄色下划线选中）；激励条"发一篇笔记，最高可得300蜂蜜（可抵现）"；相册缩略图横滑；底部黄"发布"
- B 发笔记式："取消/发笔记②/保存/发布"；虚线上传框"上传视频/照片"；标题"填写标题更容易上首页哦~"；插入行（商户/地点/菜品/物品）；关联话题#
- C 标签式："# 选择一个标签"；大正文区"记录这一刻…"；底部工具栏（相册/音乐/影视/emoji + 添加位置）
- D 动态式："记录一下吧，总有人懂你的每个瞬间"；+上传框；期待/位置/圈子/匿名行
- E 发布笔记式：图片 + "智能标题已生成"；#话题/@用户/互动组件；地点 chips；"公开可见"；"保存到相册"；红"发布笔记" + 存草稿
- F 新动态式：滤镜缩略图横滑；"#添加话题 获取更多曝光"；+上传框；添加地点/提醒谁看/谁可以看；红"发作品"
- G 极简式："想说你就多说点"；0/1000 计数；图片+上传框；圈子/合辑行；黄"发布"
- H 作品式：封面 + "编辑封面"；添加标题/作品描述；#话题/@朋友；地点；标签；"公开·所有粉丝可见"；高级设置；存草稿/发作品
- 通用铁律：顶部右"发布"按钮内容足够才点亮（灰→品牌色）；插入/关联行统一"图标+文字+>"；标题栏配激励文案（更容易被推荐/蜂蜜奖励）
**UI 生成提示词**：
```
Mobile publish/note editor page, 9:19.5, Chinese UI.
Show 2 variants side by side:
Variant 1 (note style): top bar "取消 / 发笔记 / 保存 / 发布"(orange pill). Dashed upload box "上传视频/照片" with camera icon. Title input placeholder "填写标题更容易上首页哦~". Body input with sample text. Row "插入 商户/地点 / 菜品 / 物品 >". Row "关联话题 #光合奇妙节 一起fun光芒！ x >". Row "关联商户/地点/菜品等 去选择 >".
Variant 2 (moment style): top "新动态" + red "发布". Input "分享新鲜事…". Horizontal filter thumbnails. "#添加话题 获取更多曝光 >". Upload box with +. Rows: 添加地点 / 提醒谁看 / 谁可以看（公开） each with icon + chevron.
Clean, airy, plenty of white space.
```
**黏土风封面**：黑底 + 白字"设计参考-" + 黄字"发布页" + 下方双手机截图拼贴；标题 `💥设计参考｜发布页`

## 19 人脸识别 Face Verification [实测：用户 8 张截图之 4 张人脸识别封面]
**定义**：人脸识别/真人认证流程页。
**通用骨架**：标题 → 人脸框（取景框/虚线圆/渐变剪影）→ 三条件教学 → 正反例对比（✓/✗）→ CTA → 隐私说明。
**设计要点（8 版式全收录）**：
- A 示例教学："人脸识别示例" + 人物插画；三图（光线充足✓/平视手机✓/不遮挡面部✗)；"审核通过后才可接单"；蓝"开始人脸识别"
- B 身份验证：橙色警告条（新设备提醒）；四角取景框 + 虚线圆 + 人物；checklist 三行（本人操作/光线充足/按引导完成 ✓)；"您今天还有10次认证机会"；"取消/认证"双按钮
- C 英文极简："Ready to take a selfie?"；绿圈人脸线稿；三行说明配小图（红✗)；黑"Next"
- D 剪影式："请进行人脸识别认证"；虚线圆 + 红渐变人脸剪影；三图标（确保本人/光线充足/正面手机）；黑"开始人脸识别"
- E 认证中心："认证中心" + 隐私说明；"头像本人认证✓"；示例照片；权益行（优先推荐/认证标识/高阶隐私设置）；"认证攻略"四图对比（清晰五官✓/光线明亮✓/遮挡五官✗/脸占比小✗)；橙"立即认证，获得特权"
- F 真人认证："真人认证✓"徽标；虚线人形 + 标注（五官清晰/与头像照片一致）；三张反例 ✗；说明行；紫渐变"马上认证"
- G 支付验证："人脸识别验证身份" + "仅限本人操作"；3D 人物圆框；协议勾选"阅读并同意人脸验证协议"；红"刷脸验证"
- H 采集说明："为保障账户安全 需采集人脸信息核实身份"；加密说明行；人物圆框；三图标（正对手机/网络畅通/光线充足）；蓝"开始验证"
- 通用铁律：三条件永远是"光线/正对/不遮挡"；正反例用 ✓/✗ 对比图；隐私/加密说明必备（过审）；CTA 用蓝/黑/品牌色大按钮
**UI 生成提示词**：
```
Mobile face verification page, 9:19.5, Chinese UI.
Show 2 variants side by side:
Variant 1 (tutorial): title "人脸识别示例", cute 3D character illustration in blue circle, white card with 3 mini illustrations: 光线充足 (blue check) / 平视手机 (blue check) / 不遮挡面部 (red x), note "如果认证不通过，请按照提示多尝试几次", blue button "开始人脸识别".
Variant 2 (verification): title "身份验证", orange warning banner "检测到您正在使用新的设备，为确保账户安全，请先完成身份验证。", face frame (blue corner brackets + dotted circle + person illustration), checklist card with 3 green-check rows: 1、本人操作； 2、环境光线充足； 3、按照引导完成验证；, note "您今天还有10次认证机会", two buttons "取消" outline + "认证" blue.
Trustworthy, clean, friendly.
```
**黏土风封面**：黑底 + 白字"设计参考-" + 黄字"人脸识别" + 下方双手机截图拼贴；标题 `💥设计参考｜人脸识别`

## 20 排行榜单 Ranking [实测：用户 7 张截图之 4 张排行榜单封面]
**定义**：活动/游戏排行榜页。
**通用骨架（8 屏验证）**：标题 + 规则入口 → （个人排名卡）→ 榜单切换 Tab（昨日/今日、周榜/总榜、朋友榜/全服榜）→ 前三领奖台 → 4-N 名列表 → 底部我的排名条。
**设计要点（8 版式全收录）**：
- A 小镇经营：蓝底；"小镇经营奖励"+"规则"；个人信息卡（头像/昵称/等级/排名/金币)；"等级奖励/经营排行榜"Tab；"前10名可得大奖 iPhone 16 Pro"+"提醒我"；领奖台 1st/2nd/3rd；列表（4/5/6名+等级+金币）
- B 战力榜：蓝渐变；"清凉战力榜"+奖励说明；"昨日榜单/今日榜单"切换；领奖台（TOP1粉/TOP2蓝/TOP3绿）；列表 04-09名（头像+分）；底部"未上榜 我的排名"蓝条
- C 乱涂挑战：紫底；"乱涂挑战"+"排名奖励"；前三卡片（名次+头像+进度）；列表行（名次+头像+名+进度+"查看阵容>");底部 BACK/挑战/追辑
- D 学习榜：米黄；奖杯标题"排行榜"；倒计时"每周结算倒计时：5天08时48分"；"段位/学习/魅力/校友"Tab；前三徽章卡（学习力 K 数）；列表 4-10名；底部"1w+ 我的排名 0"
- E 勋章排行：青底；"哈啰挑战赛 勋章排行"涂鸦大字；前三（251/249/243枚）；列表 4-7名（枚数）
- F 充能榜：绿底；"充能榜/月票榜"Tab；个人信息（20/本月排名）；"月榜/总榜"；领奖台"虚位以待 快抢沙发"；吉祥物；"去充能"绿按钮
- G 冲榜赢大奖：蓝底；"冲榜赢大奖"+时间；奖品展示；"周榜/总榜"切换；领奖台（星光值大数字）；列表 4/5/6名；底部"冲榜 本周175星光值"+"去分享"
- H 朋友榜：双 Tab"朋友榜/全服榜"；倒计时；"本周/上周"；领奖台（"虚位以待 叫朋友一起玩"/第1关）；"和朋友一起玩"列表 + 去分享/去冲榜
- 领奖台铁律：1/2/3 名高低错落，冠亚季配色区分；无人时写"虚位以待 快抢沙发"（占位文案）
- 倒计时/结算时间必备；"提醒我"/"去冲榜"/"去充能"CTA；底部永远是"我的排名"条（未上榜也显示）
**UI 生成提示词**：
```
Mobile ranking leaderboard page, 9:19.5, Chinese UI.
Show 2 variants side by side:
Variant 1 (battle): blue gradient background, title "清凉战力榜" + subtitle "挑战单局最高纪录、赢大奖", toggle pills "昨日榜单/今日榜单". Podium: TOP 1 (pink, tallest, avatar + name + score 2418), TOP 2 (blue, 2278), TOP 3 (green, 2140). List rows 04-09: rank number + avatar + nickname + score. Bottom blue bar "未上榜 我的排名 0".
Variant 2 (learning): cream background, trophy title "排行榜", countdown "每周结算倒计时：5天08时48分", tabs 段位/学习/魅力/校友. Top-3 badge cards with 学习力 numbers (4.26K/7.08K/2.92K). List rows 4-10: rank + avatar + name + 学习力. Bottom bar "1w+ 我的排名 0".
Festive, competitive, clear hierarchy.
```
**黏土风封面**：黑底 + 白字"设计赏析-" + 黄字"排行榜单" + 下方双手机截图拼贴；标题 `💥设计赏析｜排行榜单`

## 21 PK组件 PK Battle [实测：用户 6 张截图之 3 张PK组件封面]
**定义**：双人/双队对战组件（直播PK、游戏对战、投票PK）。
**通用骨架**：红方 vs 蓝方 → 中央 VS 大字 → 比分/票数条 → 胜/败徽章 → 倒计时。
**设计要点（10 版式全收录）**：
- A 开启PK：红蓝两方（曲目/暂无歌曲），头像 + 先唱/后唱标签，中央PK徽章，"PK 3V3 GAME"
- B 胜利：紫底，"胜利"涂鸦大字，胜方/败方徽章（胜/败）
- C 比分条：粉 133273 vs 蓝 48087，渐变比分条
- D 积分：蓝方"积分1000（+16)" vs 红方"积分992（-8)"，头像 + 称号（勇猛果断的加冈/天真烂漫的梅雅），中央VS
- E 支持：顶部"剩余支持机会1次"，红方"办公室裁判" vs 蓝方"居家播报员"，"支持TA"按钮 + 中央PK
- F 匹配：红方"我" vs 蓝方"?"，"匹配中…"
- G 骰子：蓝vs红骰子吉祥物，"与全世界的散友或是好友一同较量一下实力吧"
- H 橙蓝波浪：橙vs蓝波浪形，头像，中央金色VS
- I 主播PK：六边形头像框（蓝/粉），昵称，中央VS，倒计时"1:54"，比分条
- J 主持PK：紫底，"主持PK 0s"，双方票数（8.7w vs 1.8w），前三贡献头像，"排行榜"按钮
- 通用铁律：红vs蓝是PK的默认配色语言；中央VS永远最大；比分条用渐变表示比例；胜/败徽章盖在头像角上
**UI 生成提示词**：
```
Mobile PK battle component, 9:19.5, Chinese UI, dark background.
Top: red team card (avatar + nickname + song "《半岛铁盒》" + tag 后唱） vs blue team card (avatar + 暂无歌曲 + tag 先唱）, center hexagonal "开启PK" badge.
Middle: full-width score bar, pink 133273 vs blue 48087, gradient.
Bottom: blue panel "积分 1000（+16)" with avatar + title "勇猛果断的加冈" vs red panel "积分 992（-8)" with avatar + "天真烂漫的梅雅", big gold "VS" in center.
Second variant: purple host PK panel, "主持PK 0s", two vote counts 8.7w vs 1.8w with VS, top-3 contributor avatars, "排行榜" button.
Energetic, neon, competitive.
```
**黏土风封面**：黑底 + 白字"设计赏析-" + 黄字"PK组件" + 对战截图拼贴；标题 `💥设计赏析｜PK组件`

## 22 会员卡片 Member Card [实测：用户 6 张截图之 3 张会员卡片封面]
**定义**：会员等级展示卡（V等级/SVIP/贵族）。
**通用骨架**：大字等级（V4/Lv5/SVIP12）+ 会员名 → 3D 徽章/宝石 → 有效期/成长值 → 进度条 → CTA。
**设计要点（20 版式要点全收录）**：
- 等级命名：V1-V7 / Lv1-Lv8 / SVIP12-15 / 铂金/金卡/黑金/钛金/白银/星钻/星辰
- 配色按等级：银（铂金/白银）/ 金（金卡/黄金）/ 紫（星钻/星辰/SVIP) / 黑（黑金/至尊）
- 3D 徽章三选一：盾徽 / 钻石 / 皇冠，永远放卡片右侧
- 状态三态：当前（亮+有效期）/ 未达成（暗+未解锁+还差多少）/ 可升级（进度条+去解锁）
- 进度条文案："成长值需达到20000" / "本月成长值满900，继续加油" / "648/1200 消费分"
- 特权展示：6 个图标横排（锁定时灰+锁），"开通会员，享N项专属特权"
- CTA："立即开通"（金/紫大按钮）/ "去解锁" / "查看福利"
- 个人版：头像 + 昵称 + 到期日 + "尊享N项会员特权" + 进度条
- 皇冠/钻石等 3D 元素是"贵气感"的核心，不可省略
**UI 生成提示词**：
```
Mobile membership level cards showcase, 9:19.5, Chinese UI, black background.
2x4 grid of 8 cards, each: big level text (V4/Lv5/SVIP12/V7) + member name （铂金会员/创作等级/荣耀会员） + 3D badge (shield/diamond/crown) on right + progress bar + CTA.
Variants: V4 铂金会员 silver with shield badge "当前等级"; V3 金卡会员 gold; V6星钻等级 purple "未达成" with diamond + "立即开通"; Lv5 创作等级 black with stars; V7 black "未解锁，里程值需达到1100" with black diamond; 星辰会员V4 purple "有效期至2024年8月2日" + growth progress 103645/100000; SVIP12 pink vs SVIP15 black with crowns.
Luxurious, 3D badges, clear locked/unlocked states.
```
**黏土风封面**：黑底 + 白字"设计赏析-" + 黄字"会员卡片" + 卡片矩阵拼贴；标题 `💥设计赏析｜会员卡片`

## 23 按钮/标签 Button & Tag [实测：用户 7 张截图之 3 张按钮/标签封面]
**定义**：营销按钮/标签样式库（30 款）。
**通用铁律**：胶囊形为主；文案永远是动词（领取/开启/抢购/抽奖/收下/助力）；渐变 + 描边 + 一个小装饰（星星/眼睛/鼠标手/闹钟）；角标（x1/1人助力/值回票价/剩余2次）。
**设计要点（15 类全收录）**：
- A 紫渐变胶囊："开心收下"，描边字/白字 + 星星点缀
- B 黑底荧光：黑底 + 荧光描边，"邀请同学助力获得"/"免费开盲盒"，右上小标签"值回票价"
- C 果冻蓝：果冻质感"点击进入直播间" + 闹钟装饰；"马上抽奖"青绿斜切
- D 粉红："立即领券"粉红胶囊；"去看看>"异形
- E 黄黑撞色：黄底黑字"邀请同学助力" + 眼睛；绿"领权益" + 粉 x1 角标
- F 描边大字：紫底"马上领取"描边字；橙"一键领取" + 粉箭头
- G 奶油：奶油底"立即开启"；蓝"去看看>"
- H 盲盒黄：黄"立即抢购" + 箭头圆；"开盲盒 剩余2次抽奖机会" + 鼠标手
- I 红："开心收下"红渐变；"真朋友 听歌匹配度≥50%"
- J 黄描边字：黄"立即开启"；"收下"黄底 + 黑描边字
- K 黑底荧光字："开始摸鱼"/"Try it now"荧光描边字
- L 果冻："查看奖励"蓝果冻；橙"邀请好友助力" + 绿角标"1人助力"
- M 抽奖红：红"免费抽（有几率获得拍拍币~)" + x1黑角标；粉"立即抽盲盒" + 黄条幅"运气爆棚！送你1次抽盲盒机会"
- N 粉橙："立即参与"粉；橙"领取福利" + 箭头圆
- O 大字黄：黄底"立即出拳"大描边字
**UI 生成提示词**：
```
Marketing button style sheet, black background, 9:19.5 canvas, Chinese UI.
3x5 grid of 15 capsule buttons, each different style:
1. Purple gradient "开心收下" with white outline text + sparkles.
2. Black with neon outline "免费开盲盒" + small yellow tag "值回票价" top-right.
3. Jelly blue "点击进入直播间" with alarm clock icon.
4. Pink gradient "立即领券".
5. Yellow with black text "邀请同学助力" + cartoon eyes on top edge.
6. Green "领权益" + pink "x1" badge.
7. Purple "马上领取" with white outline text.
8. Orange "一键领取" + pink arrow.
9. Yellow "开盲盒 剩余2次抽奖机会" + cursor hand icon.
10. Black "开始摸鱼" with neon gradient outline text.
11. Blue jelly "查看奖励".
12. Orange "邀请好友助力" + green badge "1人助力".
13. Red "免费抽（有几率获得拍拍币~)" + black "x1" badge.
14. Pink "立即抽盲盒" + yellow ribbon "运气爆棚！送你1次抽盲盒机会".
15. Yellow "立即出拳" with big black-outline text.
Glossy, juicy, high click-appeal.
```
**黏土风封面**：黑底 + 白字"设计赏析-" + 黄字"按钮/标签" + 按钮矩阵拼贴；标题 `💥设计赏析｜按钮/标签`

## 24 秒杀/拼团 Flash Sale & Group Buy [实测：用户 7 张截图之 4 张秒杀/拼团封面]
**定义**：秒杀/拼团活动页。
**通用骨架（8 屏验证）**：暖色头图（大字标题 + 倒计时 + 吉祥物）→ 时间Tab/分类Tab → 商品列表（图 + 名 + 券 + 价格三件套 + 抢按钮）。
**设计要点（8 版式全收录）**：
- A 秒杀超级桶：粉红头"秒杀超级桶 狂补破价"；"整点秒杀 超级狂补"；商品卡（19点/20点/21点秒杀）；"官方补贴108元"；"秒杀价¥68"+"抢>"
- B 限时秒杀：红头"限时秒杀"+"正品保障 全场包邮 天天一元抢"；"抢购中 仅剩09:39:38"；分类Tab；商品（直降¥25，¥49.9→¥24.9秒杀价+"抢>")
- C 双11：红头"双11真5折"+"距结束15:49:30"+日历；"超值购·万人团"；商品（券后价¥240+"抢"，"已补12元")
- D 天天低价：橙头"天天有低价 低至9.9"；"无需领券 立享优惠"；"9.9元 惊喜价打车券"；"输入起终点 查看优惠"；"省钱套餐限时购 8.5折"；"马上抢购>>"；"邀好友 得好礼"
- E 省钱攻略：红头"省钱攻略 省到就是爽到"；吉祥物；"神券福袋 一单回本"；"限时抢购 最高省158元"；券宫格（¥18/¥12/¥3)；"¥0.18 含158元神券"+"去抢购"
- F 春日大放价：粉头"会员2周年 春日大放价"；"开卡抽赠好礼 100%有奖"；"年卡会员 ¥88（原价¥228)"；"限时优惠00:29:37"；"¥88立即开通"；支付方式
- G 一起拼：红头"一起拼 更便宜"+"等1000+人已成团"；"发起拼团>>24小时内邀人拼单>>成团发货"；商品（超值购 2人团，成团价¥19.93+"抢")
- H 半价券：粉红头"20元半价券 周周抢"；时间Tab（9:00抢购中/11:00未开始…）；券卡（¥20满40可用）；"本周大牌 超值折扣"（买1送1，5.0折+"立即抢购>")
- 通用铁律：头图永远暖色（红/粉/橙）；大字标题 + 倒计时缺一不可；价格三件套（原价删除线/券后价/秒杀价红）；"抢>"按钮永远红色；"已补N元"/"官方补贴"信任状
**UI 生成提示词**：
```
Mobile flash-sale page, 9:19.5, Chinese UI.
Top: red-pink header with huge white text "限时秒杀" + "正品保障 全场包邮 天天一元抢", countdown "抢购中 仅剩09:39:38", cute mascot.
Category tabs: 超级秒杀/热卖/食品水饮/个护美妆/数码家电.
Product list, each row: product image, name "雪玲妃烟酰胺樱花身体乳500g", "已售493件", price trio: ¥49.9 strikethrough → 直降¥25 → red "¥24.9 秒杀价" + red "抢>" button.
Second variant (group buy): red header "一起拼 更便宜" + "等1000+人已成团", steps "发起拼团 >> 24小时内邀人拼单 >> 成团发货", product rows with "超值购 2人团" tag + "成团价¥19.93" + red "抢" button.
Urgent, hot, price-focused.
```
**黏土风封面**：黑底 + 白字"设计赏析-" + 黄字"秒杀/拼团" + 双手机截图拼贴；标题 `💥设计赏析｜秒杀/拼团`
