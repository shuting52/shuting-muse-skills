# 组件卡 42–51｜便签、问卷、计划与记录卡

「组件设计 Prompt 库」的第 42–51 张卡全文。索引、主题变量默认值与封面通则见 [component-prompts.md](component-prompts.md)；投喂前把 `{主色}` 等变量换成项目主题值（单组件模式用主文件默认值）。

## 42 倾斜便签卡片墙 Sticky Memo Wall [实测：sample-27 右屏聊天话题卡片墙，版式变体]
**定义**：彩色便签纸式话题卡片墙，轻微旋转角度营造手工感。
**通用骨架**：分段切换（风格/记忆）→ 便签卡片墙（粉/蓝/绿/黄 pastel，±3° 旋转）→ 每张：标题＋内容两段式。
**设计要点**：
- 便签 ±3° 旋转，边缘微卷曲阴影，手工感
- pastel 四色轮换，同屏不重色
- 可配分段切换（风格/记忆）或 masonry 瀑布流
- 点击便签展开详情，带"钉住"置顶交互更佳
**UI 生成提示词**：
```
Mobile sticky memo card wall, 9:19.5, Chinese UI, clay style.
Pastel sticky notes (pink/blue/green/yellow) rotated ±3° with curled-edge shadow, title + 2-line content each.
Top segmented switch （风格/记忆）, masonry layout.
```
**黏土风封面**：黑底 + 白字"设计赏析-" + 黄字"倾斜便签卡片墙"；标题 `💥设计赏析｜倾斜便签卡片墙`

## 43 可见范围设置 Visibility Selector [实测：sample-44 右屏匿名开关、sample-45 公开可见/谁可以看、sample-46 公开范围，发布页子模式]
**定义**：发布时的可见范围选择：公开/谁可以看/提醒谁看/匿名开关。常作为发布页（18）的子模块。
**通用骨架**：锁形图标＋状态文字 → 选项列表行（公开/好友可见/仅自己/匿名）→ 部分 App 配"提醒谁看"多选。
**设计要点**：
- 选项用列表行＋单选，状态文字红色/灰色区分（公开灰/仅自己红）
- 匿名开关用 switch，开启后头像变"匿名用户"
- 放在发布页二级入口，不占一屏
- 切换后给 toast 确认（"已设为仅自己可见"）
**UI 生成提示词**：
```
Mobile visibility selector (publish sub-module), 9:19.5, Chinese UI, clay style.
Lock icon + status text, option rows: 公开 / 好友可见 / 仅自己 / 匿名发布 switch.
Selected row highlighted, toast "已设为仅自己可见" on change.
```
**黏土风封面**：黑底 + 白字"设计赏析-" + 黄字"可见范围设置"；标题 `💥设计赏析｜可见范围设置`

## 44 问卷式引导页 Quiz Onboarding [实测：sample-78 运动情况问卷、sample-81 训练目标问卷]
**定义**：吉祥物对话气泡＋插画选项卡＋顶部步骤进度条的重型 onboarding 问卷。区别于问答式偏好收集（34）：34 是轻量 emoji 选项 pill，这个是插画选项卡＋诊断感流程。
**通用骨架**：顶部步骤进度条 → 吉祥物对话气泡（"备好器械，开始蜕变鸭！"）→ 2-4 张插画选项卡 → 底部"下一步"。
**设计要点**：
- 选项卡配手绘插画（非纯 emoji），选中黄色填充＋加粗
- 吉祥物每题换一句对话，保持陪伴感
- 3-5 题，问卷结束直接进计划结果页（45），形成闭环
- 顶部进度条＋"STEP N"，可回退修改
**UI 生成提示词**：
```
Mobile quiz onboarding page, 9:19.5, Chinese UI, clay style.
Top step progress bar, duck mascot speech bubble "备好器械，开始蜕变鸭！", 4 illustrated option cards (2x2 grid), selected yellow fill.
Bottom "下一步" button.
```
**黏土风封面**：黑底 + 白字"设计赏析-" + 黄字"问卷式引导页"；标题 `💥设计赏析｜问卷式引导页`

## 45 计划结果页 Plan Result Page [实测：sample-81 消灭小肚子专属计划]
**定义**：问卷完成后生成的专属计划页：倒计时＋趋势曲线图＋诊断报告入口。
**通用骨架**：大数字倒计时（"距离实现目标，还有 28 天"）→ 趋势曲线图（体重/气质双曲线）→ 效果徽章（"预计 4 周内有效果"）→ "开启专属"CTA。
**设计要点**：
- 倒计时数字 ≥40pt，是视觉焦点
- 曲线图用双曲线对比（现在 vs 目标），配"诊断报告"入口
- 徽章给确定性（"预计 4 周内有效果"），降低决策焦虑
- CTA 用"开启专属计划"，不用"立即购买"，先价值后付费
**UI 生成提示词**：
```
Mobile plan result page, 9:19.5, Chinese UI, clay style.
Big countdown "距离实现目标，还有 28 天", dual-line trend chart (weight/figure), badge "预计 4 周内有效果", "开启专属计划" CTA button.
```
**黏土风封面**：黑底 + 白字"设计赏析-" + 黄字"计划结果页"；标题 `💥设计赏析｜计划结果页`

## 46 打卡日历条 Check-in Calendar Strip [实测：sample-82 训练主页周历]
**定义**：横向周历条，每日配吉祥物状态插画（训练/休息），附累计打卡徽章。
**通用骨架**：周一～周日横条 → 每日小插画（训练鸭/休息垫子）→ 今日高亮 → "已完成 N/28 天"徽章。
**设计要点**：
- 每日状态用插画区分（训练/休息/未到），不只靠颜色
- 今日用品牌色高亮＋"今日"标签
- 徽章："已完成 0/28 天"，黄色，强化连续性
- 点击某日可回看当日记录（配空态"这天休息了"）
**UI 生成提示词**：
```
Mobile check-in calendar strip, 9:19.5, Chinese UI, clay style.
Horizontal Mon-Sun strip, each day with tiny duck illustration (training/resting), today highlighted yellow.
Badge "已完成 12/28 天" below.
```
**黏土风封面**：黑底 + 白字"设计赏析-" + 黄字"打卡日历条"；标题 `💥设计赏析｜打卡日历条`

## 47 吊牌卡 Hang-tag Card [实测：sample-83 OPPO 参数吊牌/用户标签吊牌]
**定义**：顶部带金属圆环孔的挂签式卡片，用于商品规格或用户标签展示。
**通用骨架**：顶部圆环穿孔 → 规格行（勾选符号＋参数）→ 大数字价格区（"至高优惠 309.85 元"）→ 轻微旋转错落叠放。
**设计要点**：
- 圆环穿孔是灵魂，不可省略；卡片 ±2° 旋转叠放
- 规格行用对勾＋参数，一屏 3-5 行
- 价格区大数字＋"至高优惠"前缀，制造捡漏感
- 适合商品参数、用户标签、优惠说明三类内容
**UI 生成提示词**：
```
Mobile hang-tag cards, 9:19.5, Chinese UI, clay style.
2 hang-tag cards with metal ring holes on top, slightly rotated overlapping.
Spec rows with checkmarks, big price "至高优惠 309.85元".
```
**黏土风封面**：黑底 + 白字"设计赏析-" + 黄字"吊牌卡"；标题 `💥设计赏析｜吊牌卡`

## 48 人设选择卡 Persona Selection Card [实测：sample-84 AI 人设 6 张卡]
**定义**：AI 人设/角色选择卡：pastel 底＋blob 小怪兽插画＋添加/已添加切换按钮。
**通用骨架**：马卡龙色块底 → blob 小怪兽插画 → 人设名（一句话卖点）→ 黑色胶囊"添加"按钮。
**设计要点**：
- 一卡一色，马卡龙色系轮换（粉/蓝/绿/黄）
- 按钮状态机：黑色"添加" → 白底"已添加"，文字＋底色双变化
- 人设名要口语化（"小醋坛子""文言文气"），一句话说清性格
- 网格 2 列，支持多选
**UI 生成提示词**：
```
Mobile persona selection cards, 9:19.5, Chinese UI, clay style.
2-column grid, pastel card bg (pink/blue/green/yellow rotating), blob monster illustration, persona name "小醋坛子".
Black pill "添加" button → white "已添加" when selected.
```
**黏土风封面**：黑底 + 白字"设计赏析-" + 黄字"人设选择卡"；标题 `💥设计赏析｜人设选择卡`

## 49 头像选择器 Avatar Picker [实测：sample-80 请选择你想要的头像]
**定义**：底部弹窗内的头像九宫格选择器，含自选（相机）入口。
**通用骨架**：标题"请选择你想要的头像" → 3 列圆形头像九宫格 → "自选"相机占位格 → 取消/保存双按钮。
**设计要点**：
- 选中态：黄色描边＋右下对勾徽章
- "自选"格用相机图标虚线框，区别于预设头像
- 底部弹窗容器，保存后即时生效＋toast"头像已更新"
- 头像本身用 IP/角色形象，保持风格统一
**UI 生成提示词**：
```
Mobile avatar picker in bottom sheet, 9:19.5, Chinese UI, clay style.
3-column round avatar grid, selected has yellow ring + check badge, dashed "自选" camera cell.
"取消/保存" bottom buttons.
```
**黏土风封面**：黑底 + 白字"设计赏析-" + 黄字"头像选择器"；标题 `💥设计赏析｜头像选择器`

## 50 健康指标记录卡 Health Metric Record Card [实测：sample-88 BMI/血糖/血压/心率卡]
**定义**：健康数据的指标卡：指标名＋大数字＋参考范围＋"记录"按钮，异常配状态徽章。
**通用骨架**：指标名 → 大数字＋单位 → 参考范围 → 状态徽章（偏低/正常/偏高）→ 右置圆形＋"记录"按钮。
**设计要点**：
- 浅绿/浅蓝底圆角卡，医疗可信感
- 异常徽章：偏低橙/偏高红/正常绿，文字＋颜色双重表达
- "记录"用圆形＋按钮，强化行动感
- 无数据时给"暂无体检报告"空态插画＋上传 CTA
**UI 生成提示词**：
```
Mobile health metric record cards, 9:19.5, Chinese UI, light medical style.
Cards: BMI 22.1 / 血糖 5.6 / 血压 120/80, light green rounded cards, orange "偏低" badge on abnormal, round "+" record button right.
```
**黏土风封面**：黑底 + 白字"设计赏析-" + 黄字"健康指标记录卡"；标题 `💥设计赏析｜健康指标记录卡`

## 51 课程等级卡 Course Level Card [实测：sample-89 萌芽期/Level 1]
**定义**：课程分级卡：等级头（萌芽期/Level 1）＋课程大纲/适合对象/学习目标 checklist。
**通用骨架**：顶部色块等级区（等级名＋小插画）→ 大纲 checklist（绿/橙对勾行）→ 底部半圆选中指示。
**设计要点**：
- 等级区用色块＋插画，一眼区分 Level
- checklist 行：对勾＋一句话，3-5 行
- 选中态：底部半圆指示＋卡片描边高亮
- 横滑切换等级，配"适合我吗"测试入口更佳
**UI 生成提示词**：
```
Mobile course level cards, 9:19.5, Chinese UI, clay style.
Cards: "萌芽期" green header + mascot, checklist rows with checkmarks （大纲/适合对象/学习目标）, bottom half-circle selected indicator.
Horizontal swipe between levels.
```
**黏土风封面**：黑底 + 白字"设计赏析-" + 黄字"课程等级卡"；标题 `💥设计赏析｜课程等级卡`
