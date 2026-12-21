# 组件卡 25–31｜顶部、医疗、弹窗与通用状态

「组件设计 Prompt 库」的第 25–31 张卡全文。索引、主题变量默认值与封面通则见 [component-prompts.md](component-prompts.md)；投喂前把 `{主色}` 等变量换成项目主题值（单组件模式用主文件默认值）。

## 25 顶部视觉 Top Visual [实测：用户 8 张截图之 3 张顶部视觉封面]
**定义**：App 首页顶部 banner/头图区（第一屏上半）。
**通用骨架**：导航栏（返回+标题+图标）→ 大标题（描边字/渐变字）→ 一句 slogan → 吉祥物/插画 → 功能入口（Tab/宫格/搜索框）。
**设计要点（11 版式全收录）**：
- A 同城服务：蓝渐变顶；"同城服务·北京市"；大字"物品急送 琐事帮忙"+"一键托付 极速接单"；快递车插画；Tab（帮取/帮送/帮我买/万事帮/我的订单）；地址输入行
- B 挑战赛：蓝绿顶；"哈啰挑战赛"；30KM 徽章；"我的挑战赛 0 进行中"/"我的勋章 16 已获得"；Tab（全部/星座系列/骑行运动会…）
- C 深圳服务："深圳· 推荐/附近"；"新用户专享福利"+"立即查看>"；人物插画；搜索框"户外设备租赁"；宫格（日常保洁/保姆月嫂/放心搬家/家电维修…）
- D 精选主理人：青绿顶；"精选主理人 SELECTED OWNER-PRINCIPAL"+"社区排行榜"；吉祥物；"杭州周末玩俱乐部"+"历史举办了115场活动"；slogan"户外找搭子，快乐供电所"
- E 恋爱人格："测测你的恋爱人格"+"获取专属恋爱方案"；"立即测试>"；黄鸭吉祥物；搜索框；功能卡（追爱键盘/知知老师）
- F 萌宠生活馆："萌宠生活馆"+"宠物服务来宠物之家"；柴犬；搜索框"成都·输入套餐名称"；功能卡（宠物服务/上门宠托/闪电送宠）
- G 滴滴顺风车：绿顶；"乘客/车主/车生活"；大字"欢迎使用 滴滴顺风车"；地图；常用车点
- H 高铁管家："高铁管家 铁定有票"渐变大字；"出票方案全 出行有保障"；吉祥物开箱；"免费领7元火车票红包+VIP光速抢票券！"
- I 盲盒："推荐/潮玩/模玩/卡牌/谷子"Tab；"开箱抽得心仪盲盒"；开奖条；"夏日光年 梦想启航"+"立即前往"
- J 附近活动："附近活动 新玩法，拼好玩！"；Tab（新年打卡/全部/密室/剧本杀…）；活动卡（周六|环骑青山湖…+"上车"）
- K 闲鱼公益："闲鱼公益宝贝"+"卖闲置也能做公益"；鱼吉祥物；流程"1发布宝贝>2买家购买>3交易成功>4公益捐赠"；"累计已发布318845个公益宝贝"；"累计捐赠金额120.6万元"
- 通用铁律：底色永远渐变（蓝/绿/粉）；大标题用描边字或渐变字；吉祥物/插画占右半屏；slogan 一句话说清价值；功能入口紧跟其下（Tab/宫格/搜索三选一）
**UI 生成提示词**：
```
Mobile app home top visual, 9:19.5, Chinese UI.
Show 2 variants side by side:
Variant 1 (city service): blue gradient header, nav "同城服务·北京市", huge bold title "物品急送 琐事帮忙" + subtitle "一键托付 极速接单", delivery truck illustration on right, tab row （帮取/帮送/帮我买/万事帮/我的订单）, address input rows below.
Variant 2 (pet): light green header, huge title "萌宠生活馆" + subtitle "宠物服务来宠物之家", cute Shiba illustration, search bar "成都 · 输入套餐名称" with black search button, 3 function cards （宠物服务/上门宠托/闪电送宠） with illustrations.
Big outlined/gradient titles, mascot on right half, one-line slogan, functional entries below.
```
**黏土风封面**：黑底 + 白字"设计赏析-" + 黄字"顶部视觉" + 头图拼贴；标题 `💥设计赏析｜顶部视觉`

## 26 TAB切换 Top Tabs [实测：用户 8 张截图之 4 张TAB切换封面]
**定义**：顶部横滑 Tab 切换条（非底部导航）。
**选中态四手法**：胶囊 / 下划线 / 背景块 / 异形标签，未选中一律灰字。
**设计要点（24 条全收录）**：
- 胶囊类：绿胶囊"周末游🔥🔥🔥"+"限时福利倒计时"；黑胶囊"全部"+绿剪刀；蓝胶囊"出行榜"；黄标签"特价出行"+笑脸
- 下划线类：黑字+黄下划线"大家都在买"；黑大字+红下划线"收藏"；蓝字+蓝下划线"余票监控"（+红角标"成功率高")；"火车票"黑大字+黄下划线；"蔬菜水果"+绿波浪线；"全部"+黄绿波浪线
- 背景块类：灰底块"全部"+红心；黄块"推荐 猜你喜欢"（+副标题）；黄块"旅行灵感 甄选旅行好货"；绿块"推荐"
- 异形类："住家 生活起居"白卡凸起；"合租"黄标签凸起（顶部小房子插画）；"宠物专送"白卡凸起+橙下划线+"促"角标
- 大字类：黑大字"消息"+黄下划线（+红点）；"北京·"+黑点 vs "必游榜>"黄渐变
- 图标类："NEW 上新"黑圆+字；紫渐变"礼遇/时尚"+图标
- 装饰：🔥/波浪线/角标（促/成功率高）/副标题（猜你喜欢/短途好去处）
- 通用铁律：选中黑字 + 未选中灰字是底线；至少有一种装饰（下划线/胶囊/角标）；可横滑时末尾露半个表示可滑
**UI 生成提示词**：
```
Mobile top tab bar style sheet, black background, 9:19.5 canvas, Chinese UI.
4x6 grid of 24 tab bars, each different selected-state style:
Row 1: green capsule "周末游🔥🔥🔥" with countdown "限时福利：00:00:40" / black text "大家都在买" with yellow underline / "药品管理" black with blue underline vs gray "用药计划" / gray block "全部" with red heart.
Row 2: big black "消息" with yellow underline + red dots / "NEW 上新" black circle / purple gradient "礼遇" with gift icon / big black "收藏" with red underline.
Row 3: black capsule "全部" with green scissors vs gray "喂猫/喂狗/喂鸟" / yellow block "推荐 猜你喜欢" / yellow tag "合租" popped up with tiny house illustration.
Row 4: blue text "余票监控" with blue underline + red badge "成功率高" / "火车票" big black with yellow underline / green wave "领优惠" vs black "用里程" / white popped card "宠物专送" with orange underline.
Selected = black text + one decoration (capsule/underline/block/tag), unselected = gray text.
Playful, varied, high contrast.
```
**黏土风封面**：黑底 + 白字"设计赏析-" + 黄字"TAB切换" + Tab条拼贴；标题 `💥设计赏析｜TAB切换`

## 27 医疗/健康 Medical & Health [实测：用户 7 张截图之 4 张医疗/健康封面]
**定义**：医疗健康类 App 页面（AI问诊、健康档案、问医生、保障）。
**通用骨架**：信任状（医生/三甲/认证）→ 数据卡（指标+记录按钮）→ 功能入口 → 隐私提示。
**设计要点（8 版式全收录）**：
- A AI解读：Tab（对话/发现）；"AI智能解读报告"；行（拍照/上传照片/上传PDF文件 + 去拍照/去上传）；底部输入"有什么健康问题需要问我吗~"；底部Tab（首页/健康甄选/AI健康管家/医保/我的）
- B 健康档案：用户头像；"运动健康AI·步数"曲线图（周三-周二）；"近7日步数偏少，多走路，健康快乐不迷路！"；Tab（就医资料夹/健康史/用药计划/我的药箱）；"门诊病历/门诊处方/出院记录"+"点击上传"；蓝条"隐私隐藏"
- C 健康助手："夸克健康助手"；医生插画；气泡"Hi，我是你的健康助手 请问有什么健康问题吗？"；"每日谣言粉碎机"（对/不对投票）；"健康科普"卡（指甲侧面倒刺…）；底部功能（症状自查/报告解读/在线问诊/AI自测）
- D 问医生："问医生/问诊记录"；"用药咨询 指导选药、用药"+"极速问诊 看病、指导治疗"双卡；信任状（执业药师/三甲医院医生/平均30秒回复）；科室宫格（呼吸内科/耳鼻喉科/儿科/消化内科/妇产科/皮肤性病科/泌尿男科/心血管内科/内分泌科/神经内科/中医科）；"选药贴士"（眼耳鼻喉/两性健康/胃肠肝胆…）；药品列表
- E 健康档案2：用户"用户215822… 本人 女 0岁"；"档案完整度15%"；"六维健康测评"；"健康画像"（人体3D+定制体检套餐）；部位Tab（头部/颈部/胸部）；"健康记录"（问诊记录/用药记录/体检报告/挂号记录）
- F 补充保障："补充保障专区·宁波"；"家庭保障/我的/家人/订阅"；三圆环（补充医保/基础医保/重疾保障 未激活）；"保障程度低 0%"；"全家无忧保（0免赔）"+"去看看"；"康医保（普惠版）"
- G 健康监测："健康监测/体检报告/就医记录/健康小结/生活习惯"Tab；"基础数据"（18.3 BMI/170 身高/53 体重 +记录）；"血糖信息 3.9-6.1"；"血压信息 90-140/60-90"；"心率数据 --"
- H 京东健康："JDH京东健康"；搜索框；Tab（推荐/正品好药/医疗器械/保健滋补/到店服务）；"在线问医生/京东大药房"双卡；"秒问京医 30秒极速接诊"；功能宫格（家庭医生/找医生/宠物医院/按方抓药）
- 通用铁律：配色永远医疗绿/蓝（信任感）；信任状三件套（执业药师/三甲/国家认证）；数据卡 = 指标大字 + "+记录"按钮；隐私提示必备（蓝条/小字）
**UI 生成提示词**：
```
Mobile medical health app pages, 9:19.5, Chinese UI, medical green/blue palette (#00C389 / #2E9BFF).
Show 2 variants side by side:
Variant 1 (AI health assistant): top nav "健康助手", doctor illustration, chat bubble "Hi，我是你的健康助手 请问有什么健康问题吗？", "每日谣言粉碎机" card with 对/不对 vote buttons, "健康科普" cards row （症状自查/报告解读/在线问诊/AI自测）.
Variant 2 (health record): "健康档案" title, user row, "运动健康AI·步数" card with 7-day step line chart, "近7日步数偏少，多走路，健康快乐不迷路！", tabs （就医资料夹/健康史/用药计划/我的药箱）, upload rows （门诊病历/门诊处方/出院记录 + 点击上传）, blue privacy bar.
Trustworthy, clean, data-forward.
```
**黏土风封面**：黑底 + 白字"设计赏析-" + 黄字"医疗/健康" + 双手机截图拼贴；标题 `💥设计赏析｜医疗/健康`

## 28 异形弹窗 Irregular Popup [实测：用户 3 张异形弹窗封面]
**定义**：中央悬浮的营销弹窗，容器形状不规则（区别于底部弹窗的底部升起操作面板）。
**通用骨架**：异形容器（3D质感）→ 大字标题（金额/权益）→ 副标题 → 胶囊 CTA → 装饰元素顶出容器。
**设计要点（27 款全收录）**：
- 形状即内容：罐子装券（50元券/88小时会员）/ 卷轴表遗憾（"很遗憾！你还没集齐5个字群"）/ 云朵表未创建（"还未创建宠物"）/ 拍立得（拍拍乐公仔兑换券）/ 扭蛋机（猫爪）/ 盲盒（火车票盲盒）/ 圣诞树（2023迎新特惠）/ 招财猫（吞金兽领920元红包）/ 中国结挂饰（冲66)
- 大字永远是金额或权益："88小时会员"/"50元券"/"920元红包"/"123元现金"/"0.66元"/"¥176"/"3999元现金红包"
- CTA 胶囊按钮："知道了"/"立即领取"/"马上领钱"/"免费开盲盒"/"去挑战"/"开始学习"
- 装饰顶出：星星/挂饰/书本/猫头鹰从容器顶部探出
- 双按钮版："就它了！/重新换一张"（火车票盲盒）；"查看详情/我知道了"
- 券版：三券横排（¥20机票/¥50门票/¥20酒店），"开启白银之旅"
- 抽奖版："¥50/¥118/¥220"三档，"再抽一次"，"离大奖仅一步之遥"
- 挽留版 [实测：sample-92]：粉色系，"再想想吧"＋超大描边价格数字"¥176"＋"还有限时赠品"紧迫感文案＋平台图标行
- 通用铁律：形状先讲故事，文字只讲金额；一个弹窗只讲一件事；CTA 永远胶囊大按钮
**UI 生成提示词**：
```
Irregular-shaped marketing popup designs, black background, 9:19.5 canvas, Chinese UI.
3x3 grid of 9 popups, each with a different irregular 3D container:
1. Pink glass jar with "50元券" ribbon + red capsule "立即领取".
2. Purple scroll with "很遗憾！你还没集齐5个字群 集齐后再来开奖赢豪礼~" + orange "知道了".
3. White cloud with "还未创建宠物 需要先创建宠物形象，才可以抽取盲盒" + black "我知道啦".
4. Pink polaroid ticket "拍拍乐公仔 兑换券 1234567 8901234".
5. Cat-paw gashapon machine with colorful capsules.
6. Christmas tree with "2023迎新特惠" ribbon + green "立即查看".
7. Lucky cat with "吞金兽邀你 领920元红包" + red "领".
8. Train ticket blind box "智行火车盲盒 抽到爽再付款" + black "免费开盲盒".
9. Purple "离大奖仅一步之遥" with ¥50/¥118/¥220 three tiers + "再抽一次".
Big amount/benefit text, capsule CTA, decorations popping out of container top. Juicy 3D, festive.
```
**黏土风封面**：黑底 + 白字"设计赏析-" + 黄字"异形弹窗" + 弹窗矩阵拼贴；标题 `💥设计赏析｜异形弹窗`

## 29 表单输入 Form Input [通用：高频刚需，非实测]
**定义**：输入框/选择器/开关/步进器。
**通用骨架**：标签 → 输入区（左图标+占位文案+右清除/眼睛）→ 校验文案 → 提交按钮。
**设计要点**：
- 聚焦态：边框变主色 + 轻微上浮，失焦恢复
- 错误态：红边 + 红字一句人话（"手机号不对，再看看"），不甩错误码
- 禁用态：灰底 + 灰字
- 开关：iOS 式，选中主色
- 步进器：- 1 + 胶囊组
- 提交按钮：内容为空时禁用灰，填完变主色（状态诚实）
**UI 生成提示词**：
```
Mobile form inputs, 9:19.5, Chinese UI, cute clay style.
Show: text input with label "手机号", focused state with orange border; error state "验证码不对，再试一次" in red; toggle switch on/off; stepper "- 1 +"; submit button disabled gray vs enabled orange.
States: default / focused / error / disabled.
```
**黏土风封面**：黑底 + 白字"设计赏析-" + 黄字"表单输入"；标题 `💥设计赏析｜表单输入`

## 30 空状态与异常页 Empty & Error [通用：高频刚需，非实测]
**定义**：无内容/加载失败/网络错误/404。
**通用骨架**：吉祥物（沮丧/睡觉）→ 一句话安慰 → 一个 CTA。
**设计要点**：
- 文案说人话："这里空空如也" / "网络开小差了" / "页面去旅行了"
- 必须有一个 CTA："去逛逛" / "重新加载" / "回首页"
- 空状态和错误页视觉区分：空=浅色吉祥物，错误=深色+重试
- 禁止只有文字的"暂无数据"（反模式 #6）
**UI 生成提示词**：
```
Mobile empty and error states, 9:19.5, Chinese UI, clay style.
3 panels: empty (sleeping mascot + "这里空空如也" + orange CTA "去逛逛"); network error (dizzy mascot + "网络开小差了" + "重新加载"); 404 (mascot with map + "页面去旅行了" + "回首页").
One mascot + one line + one CTA each.
```
**黏土风封面**：黑底 + 白字"设计赏析-" + 黄字"空状态"；标题 `💥设计赏析｜空状态与异常页`

## 31 订单卡片 Order Card [通用：高频刚需，非实测]
**定义**：订单/账单列表卡。
**通用骨架**：状态标签（色块）→ 商品/服务行（图+名+规格）→ 金额行 → 操作按钮。
**设计要点**：
- 状态色：待付款橙 / 进行中蓝 / 已完成灰 / 退款中紫
- 金额右对齐，加粗；实付标红
- 操作按钮按状态：待付款（取消订单/去支付）/ 已完成（再来一单/评价）
- 时间线：重要订单加"已接单→进行中→已完成" mini 进度
**UI 生成提示词**：
```
Mobile order cards, 9:19.5, Chinese UI, clay style.
3 cards: 待付款 (orange tag, "取消订单" outline + "去支付" orange), 进行中 (blue tag + mini timeline), 已完成 (gray tag, "再来一单" + "评价").
Each: product row (thumb + name + spec), amount right-aligned bold, real pay in red.
```
**黏土风封面**：黑底 + 白字"设计赏析-" + 黄字"订单卡片"；标题 `💥设计赏析｜订单卡片`
