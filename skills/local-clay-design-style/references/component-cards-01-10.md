# 组件卡 01–10｜基础与导航

「组件设计 Prompt 库」的第 01–10 张卡全文。索引、主题变量默认值与封面通则见 [component-prompts.md](component-prompts.md)；投喂前把 `{主色}` 等变量换成项目主题值（单组件模式用主文件默认值）。

## 01 启动页 Splash
**定义**：App 冷启动时的品牌展示页，1~2 秒。
**设计要点**：品牌 logo 居中或居上；slogan 一句话；背景用品牌主色渐变或纯色；可加 subtle 动效示意（logo 浮现）；底部小字版本号/备案。
**UI 生成提示词**：
```
Mobile app splash screen, 9:19.5 vertical, Chinese UI.
Background: gradient from {主色} to {深色}, subtle grain texture.
Center: minimalist app logo mark (house/key abstract icon), white, with soft glow.
Below logo: bold white Chinese app name, letter-spaced; one-line slogan in 60% white.
Bottom: tiny light text "v1.0.0".
Style: premium, clean, no photo, generous negative space.
```
**黏土风封面**：卡片 A；标题 `💥设计赏析｜启动页`

## 02 启动图标 App Icon
**定义**：桌面图标，圆角矩形，强识别。
**设计要点**：单一图形符号（项目核心意象）；主色底或深色底；避免细小文字；iOS/Android 圆角适配。
**UI 生成提示词**：
```
App icon design, rounded square, flat vector style.
Background: solid {主色} with subtle diagonal highlight.
Center: single bold white glyph combining house roof + keyhole, geometric, no text, no fine details.
High contrast, recognizable at small size, no shadows overload.
Present on light and dark mock backgrounds.
```
**黏土风封面**：卡片 A；标题 `💥设计赏析｜启动图标`

## 03 底部 Tab Bar [实测：用户 7 张截图之 3 张底部TAB封面]
**定义**：App 主导航，3~5 个 tab。
**设计要点（7 套图标风格全收录）**：
- A 荧光描边：未选中细线稿 → 选中黑底 + 荧光绿描边 + 内部小图形
- B 局部填色：dictionary/translation/class/discovery/mine，英文小字；选中局部填粉红
- C 吉祥物：首页/地图/搭子/我的；未选中黑剪影 → 选中绿紫渐变吉祥物
- D 圆底座：圆形底座 + 线稿；选中底座内图标填绿
- E 中英双语：首页/发现/会员/我的 + HOME PAGE/FIND/MEMBER/MY；选中图标绿填充
- F 全英文：HOME/FIND/GAME/MINE；选中绿描边
- G 点缀色：首页/找图/圈子/我的；选中图标加粉色点缀
- 选中态三手法：填充色块 / 描边变色 / 局部填色；中英双语标签是她的常用格式
**UI 生成提示词**：
```
Mobile app bottom tab bar icon set showcase, 9:19.5, Chinese UI.
White rounded card on black background, two rows: top row 4 unselected icons (thin black line style): home / map pin / chat / profile;
bottom row the same 4 icons in SELECTED state: solid black fill with neon green (#B6FF5C) outline glow + tiny inner graphic.
Below: second card with 5 tabs: dictionary / translation / class / discovery / mine, English small gray labels under icons; selected state = partial pink fill on icon.
Style: cute, bold, high contrast between selected/unselected.
Also show a mascot variant: 4 tabs （首页/地图/搭子/我的） where unselected = black silhouette mascot, selected = green-purple gradient mascot.
```
**黏土风封面**：黑底 + 白字"设计赏析-" + 黄字"底部TAB" + 白卡图标矩阵（未选中/选中两行对比）；标题 `💥设计赏析｜底部TAB`

## 04 底部弹窗 Bottom Sheet [实测：用户 8 张截图之 5 张底部弹窗封面]
**定义**：从底部升起的操作面板，半屏或全屏。
**通用骨架**：顶部圆角 + 小把手/装饰 → 大标题 + 吉祥物 → 内容区（权益卡/金额宫格/品牌宫格/功能列表）→ 底部大 CTA → 右上 X 关闭。
**设计要点（8 版式全收录）**：
- A 选课："帮你选课提升 资深教师|限时免费送"；权益卡（专属学习规划/1v1学情分析/免费精讲课程/400元优惠券）；"全部收下！"
- B 花呗10周年："花呗10周年 新了一点"；"领取你的花呗10周年礼包"；品牌宫格（生日快乐气泡+321）；品牌名（闲鱼/NBA/滴滴/饿了么/飞猪）
- C 家庭中心："家庭中心3大权益 让家庭管理更便捷"；01/02/03（免绑户号代缴费/共享记录全员查/在线提醒少逾期）；"立即创建家庭中心"
- D 充值："别错过你们的缘分"；金额宫格（10/65/300/1050/3150/5550，"首充"角标）；"19.00"+"充值"
- E 资产："我的资产"；金币6/钻石0；"今天"流水（解锁累计售出任务+3/出售满分蛋粽+3)；"—没有更多了—"
- F 温馨守护："温馨守护" + 爱心；"功能一 签约自动续费提醒 / 功能二 大额消费提醒"；"稍后了解/邀请亲友"
- G 行程结束："V7会员 行程已顺利结束 里程值+2.8"；司机卡（屠师傅 快车 合计14.70元）；"开发票/联系客服/感谢红包"；"免费感谢司机师傅 百万免费感谢红包"；"谢谢TA"
- H 拍立得："2022 06/20"拍立得风；猫照片 + "MEOW~"；"今日富豪喵：四月"+"我也想上榜>>"；"开心收下"
- 通用铁律：标题永远配吉祥物/插画；CTA 是品牌色大按钮；金额类用宫格 + "首充"角标；右上 X 必备
**UI 生成提示词**：
```
Mobile bottom sheet popup, 9:19.5, Chinese UI, over dimmed app content (40% black overlay).
Show 2 variants side by side:
Variant 1 (course): white sheet, top rounded 24px with drag handle. Big title "帮你选课提升" + orange "资深教师 | 限时免费送". 4 benefit cards: 专属学习规划/1v1学情分析/免费精讲课程/400元优惠券， each with cute illustration. Orange CTA "全部收下！". Close X top-right.
Variant 2 (family): white sheet, title "家庭中心3大权益" + subtitle "让家庭管理更便捷 让每一份爱被看见". 3 numbered columns 01/02/03: 免绑户号代缴费/共享记录全员查/在线提醒少逾期， each with icon + tag （家人代缴/家庭月报/出账提醒）. Orange CTA "立即创建家庭中心".
Cute mascot peeking from top edge of sheet.
```
**黏土风封面**：黑底 + 白字"设计赏析-" + 黄字"底部弹窗" + 弹窗拼贴；标题 `💥设计赏析｜底部弹窗`

## 05 主题 UI 配色 Theme
**定义**：整套 App 的色彩/字体/圆角规范展示图。
**设计要点**：主色+深色+背景+成功/警示+文字三级灰；色卡带色值；字体层级示例；圆角/阴影示例。
**UI 生成提示词**：
```
UI design system style tile, 16:9 landscape poster, Chinese labels.
Left: 5 large color swatches with hex codes: primary {主色}, dark {深色}, background {背景色}, success #12B76A, alert #F04438.
Middle: typography scale samples: 28px bold headline / 16px body / 12px caption, Chinese text.
Right: corner radius samples ({圆角} card, 12px button, full pill), button styles (primary filled, outline, text).
Dark section at bottom showing dark-mode mapping.
Clean spec-sheet layout, grid aligned.
```
**黏土风封面**：卡片 D；标题 `💥设计参考｜主题配色`

## 06 搜索 Search
**定义**：搜索页 = 搜索框 + 历史 + 热搜。
**设计要点**：搜索框圆角胶囊常驻顶部；历史词可删除/一键清空；热搜带排名色块；空结果状态。
**UI 生成提示词**：
```
Mobile app search page, 9:19.5, Chinese UI.
Top: rounded search bar with magnifier icon, placeholder "搜索房源/小区/地铁站", {主色} cursor.
Section 1 "搜索历史" with trash icon: 6 pill-shaped history chips, one with long-press delete "x".
Section 2 "热搜榜": 10 rows, rank 1-3 in {主色} numbers, rest gray, each with topic text + "热" flame badge on top3.
Empty state variant: illustration + "试试搜索你感兴趣的内容".
Background {背景色}, cards white {圆角}.
```
**黏土风封面**：卡片 A；标题 `💥设计赏析｜搜索页`

## 07 关键词筛选 Filter Chips [实测：用户 8 张截图之 4 张关键词筛选封面]
**定义**：多选标签组（兴趣/偏好/筛选），不止横滑 chips。
**设计要点（7 版式全收录）**：
- A 词云胶囊：吉祥物 + 引用式标题，彩色胶囊多角度散布（大小/颜色/旋转各异），黑"下一步"
- B 异形标签：灰色三角/圆/方异形标签（少淑/甜酷/辣妹/名媛…），右上"已选0个"计数，未选 CTA 置灰"选好了"
- C 圆形+计数：顶部 Tab 分类 + 圆形标签，选中变青色圆；"- 已选择3，还可以选择7个 -"；已选胶囊可删（×）；黑"下一步"
- D 便利贴：彩色便利贴卡片，标题 + 一句描述，错落排布
- E 星空关键词："点亮✦ 感兴趣的内容"，关键词星空散布（部分带图），底部"关注3个兴趣标签进入"黑胶囊 + "跳过直接进入"
- F 分组多选：三组白卡（心情/口味/量），卡内胶囊多选，选中黑底；底部"随机一下/今日特调"双按钮
- G 气泡球：大气泡球为选中态（含图），小灰球未选；"下一步（已选2个）"蓝渐变按钮
- 通用：选中态必须一眼可辨（变色/变底/加框三选一）；计数文案（已选N个/还可选N个）；未选 CTA 置灰
**UI 生成提示词**：
```
Mobile interest-tag selection page, 9:19.5, Chinese UI.
Show 2 variants side by side:
Variant 1 (bubble): title "选择你感兴趣的音乐标签", subtitle "你的选择将获取更精准的推荐哦～". Floating bubbles of different sizes: one large blue bubble "流派" with cassette illustration (selected), small gray bubbles "嘻哈/R&B/流行/电子/民谣/国风/独立/摇滚/古典/爵士/语种". Bottom blue gradient button "下一步（已选2个）".
Variant 2 (grouped cards): light blue background, title "今天想喝点什么？". 3 white cards: "此刻的你心情如何呢？" with emoji pills (开心/无感/满足/难过/我的心情我定义), "想来一杯什么口味的酒呢" with pills (酸酸的/甜甜的/劲辣的/偏苦的), "不醉不归 or 小酌一杯？" with pills. Selected pills black background white text. Bottom: two buttons "随机一下" outline + "今日特调" black.
Playful, colorful, clear selected states.
```
**黏土风封面**：黑底 + 白字"设计赏析-" + 黄字"关键词筛选" + 下方双手机截图拼贴；标题 `💥设计赏析｜关键词筛选`

## 08 公告跑马灯 Marquee
**定义**：顶部滚动公告条。
**设计要点**：喇叭图标+单行滚动文字；可关闭；重要公告用主色底。
**UI 生成提示词**：
```
Mobile app home screen top area, 9:19.5, Chinese UI.
Below search bar: announcement marquee bar, light orange background (#FFF3E8), megaphone icon in {主色}, single-line scrolling text "平台公告：本周六海淀区集中看房专场…", close "x" on right.
Show 2 variants stacked: default marquee + urgent version with {主色} background white text.
Rest of screen: blurred home content behind.
```
**黏土风封面**：卡片 A；标题 `💥设计参考｜公告跑马灯`

## 09 更新弹窗 Update Dialog
**定义**：版本更新提示弹窗。
**设计要点**：居中卡片；新功能 3 条 bullet；"立即更新"主按钮 + "稍后再说"；强制更新时无关闭。
**UI 生成提示词**：
```
Mobile app update dialog, 9:19.5, Chinese UI, dimmed background.
Centered white card {圆角} 20px, top illustration (rocket, {主色} tones).
Title "发现新版本 v2.3.0", 3 bullet changelog lines with check icons.
Two buttons: primary {主色} "立即更新", text button "稍后再说".
Second variant: force-update with single button and no close icon.
```
**黏土风封面**：卡片 A；标题 `💥设计参考｜更新弹窗`

## 10 个人主页 Profile [实测：用户 7 张截图之 3 张个人主页封面]
**定义**："我的"页 = 用户信息 + 功能入口。
**通用骨架（6 屏验证）**：顶部区（头像+昵称+ID+设置/编辑）→ 数据行（3-4 个数字）→ 会员/资产横幅 → 功能宫格 → 列表 → （动态流）。
**设计要点（6 版式全收录）**：
- A 社交版：数据行（好友/关注/粉丝/访客）；会员横幅"开通解锁13大会员特权"+"立即开通"；宫格（我的钱包/幸运签到/认证/收益/任务/道具商城/背包/邀请赚钱）；开关行（语音通话/视频通话/匹配接听）；设置行（聊天设置/女神权益/贵族/我的成就）
- B 任务版："资料完善度50%"；双卡（我的钱包/文撩商城）；任务中心（7天签到横滑）；常用功能 12 宫格（会员中心/我的动态/邀请好友/亲密鹦群/认证中心/我的相册/我的等级/美颜设置/青少年模式/账号安全/联系客服/社区规范/系统设置）
- C 直播版：绿渐变顶；"完善资料领好礼"；"我的资产"（钻石/金币）；魅力值/财富值双卡；常用功能（礼物墙/关系/师徒/森友会）；个人功能（动态/战绩/成就/等级/背包/任务/商城/称号）
- D 宠物版：青绿顶 + 吉祥物 + HELLO~气泡；数据行（胖豆/关注/粉丝/获赞）；"添加我的爱宠"；功能行（每日签到/胖豆商城/邀请好友）；动态/赞过/活动 Tab + 动态流
- E 未登录版：黄绿渐变顶"登录/注册"；会员横幅"开通会员，解锁10+尊享特权"+皇冠+4特权图标；双卡（我的消息/我的收藏）；通知横幅"开启通知权限"；列表（五星好评/帮助中心/意见反馈）
- F 健康版：绿渐变顶"点击登录"；会员横幅"轻食Go会员中心 终身会员限时98元"；功能行（我的目标/+微信群/+QQ群/赏个好评）；内容卡（助教一对一/断食小知识）；"自我挑战"（戒肉食7天 GO)；更多工具
- 通用铁律：会员横幅永远在数据行下方、宫格上方；宫格 4 列，图标+文字；未登录态用渐变顶 + 大"登录/注册"
**UI 生成提示词**：
```
Mobile app profile page "我的", 9:19.5, Chinese UI.
Show 2 variants side by side:
Variant 1 (social): top edit + settings icons, avatar + nickname "杰瑞" + ID badge, stats row 好友 0 / 关注 1 / 粉丝 0 / 访客 1. Dark member banner "开通解锁13大会员特权" + gold "立即开通" button. 4x2 icon grid: 我的钱包/幸运签到/认证/收益/任务/道具商城/背包/邀请赚钱. Toggle rows: 语音通话/视频通话/匹配接听 (off). List: 聊天设置/女神权益/贵族/我的成就.
Variant 2 (pet): teal gradient header with mascot + "HELLO~" bubble, avatar + "Hyacinth-xu" + ID, stats 胖豆 0 / 关注 4 / 粉丝 0 / 获赞 0, "添加我的爱宠" row, 3 functions （每日签到/胖豆商城/邀请好友）, tabs 动态/赞过/活动 + feed cards below.
Cute, colorful icons, clean.
```
**黏土风封面**：黑底 + 白字"设计赏析-" + 黄字"个人主页" + 下方双手机截图拼贴；标题 `💥设计赏析｜个人主页`
