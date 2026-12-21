---
name: universal-real-life-emoji-sticker-sheet
description: >
  根据用户上传的参考人物图片，创建具有稳定人物身份、统一视觉风格、
  明确情绪动作和准确文字的真人社交表情包贴纸合集。
  支持3×3、4×4、5×5等宫格布局，以及上班、外卖、可爱、搞怪、
  恋爱、日常、节日、社恐、打工人等主题。
version: 1.0.0
language: zh-CN
category: image-generation
---

# 万能真人表情包贴纸生成 Skill

## 1. Skill 目标

本 Skill 用于根据用户上传的参考人物图片，设计和生成一套完整的真人社交反应表情包贴纸。

生成结果必须同时满足以下目标：

1. 所有贴纸中的人物都来自同一张参考图。
2. 每个贴纸保持稳定、可识别的人物身份。
3. 不同贴纸之间拥有不同的情绪、姿势、手势和文字。
4. 每个贴纸都是独立、完整、可裁切使用的闭合轮廓。
5. 文字必须准确、清晰、无错别字、无乱码。
6. 画面整体具有统一的Y2K果冻、半透明、轻微珍珠光泽和少量Chrome视觉效果。
7. 支持不同主题、不同宫格数量和不同社交使用场景。
8. 适合生成微信表情包、聊天贴纸、社交媒体素材、聊天反应图和个人IP表情包。

---

# 2. 适用场景

本 Skill 可用于制作以下类型的表情包：

- 上班与职场
- 外卖与美食
- 可爱日常
- 搞怪反应
- 恋爱聊天
- 朋友互怼
- 社恐表达
- 打工人情绪
- 早安晚安
- 节日祝福
- 生日祝福
- 旅行出行
- 游戏聊天
- 追剧反应
- 学习生活
- 健身打卡
- 购物消费
- 情绪安慰
- 拒绝内耗
- 周末生活
- 自定义主题

---

# 3. 用户输入格式

用户可以用自然语言提出需求，也可以按照以下格式提供：

```text
主题：
例如：上班、外卖、可爱、搞怪、恋爱、社恐

宫格：
例如：3×3、4×4、5×5

贴纸数量：
例如：9枚、16枚、25枚

参考人物：
使用上传的参考图作为唯一身份来源

人物数量：
单人 / 双人 / 多人

文字：
自动生成 / 用户提供固定文字

语言：
简体中文 / 繁体中文 / 英文 / 中英混合

视觉风格：
Y2K果冻 / 软萌 / 搞怪 / 高级感 / 清透 / 自定义

背景：
默认纯白 #FFFFFF

特殊要求：
例如：保留耳环、保留长发、保留眼镜、不要改变年龄等
```

如果用户没有提供某一项，应使用以下默认值：

```text
主题：日常社交反应
宫格：4×4
贴纸数量：16枚
人物数量：单人
文字：根据主题自动生成
语言：简体中文
视觉风格：成人真人Y2K果冻贴纸
背景：纯白 #FFFFFF
边框：白色描边加极细灰色外边缘
```

---

# 4. 默认设计参数

## 4.1 画布

```text
Canvas background: pure white #FFFFFF
Layout: clean [GRID] grid
Grid lines: none
Cell borders: none
Scene background: none
```

禁止添加：

- 场景
- 房间
- 街道
- 桌面
- 渐变背景
- 纹理背景
- 光斑
- 彩色背景
- 网格框线
- 水印
- Logo
- 品牌元素

---

## 4.2 人物构图

每个贴纸默认使用胸像或半身构图：

```text
Composition:
- adult chest-up digital portrait;
- clear face and upper body;
- natural shoulders;
- expressive head and hand gestures;
- enough empty space around the sticker;
- no cropping;
- no overlap with neighboring cells.
```

人物应保持：

- 成人年龄感
- 参考图中的脸型
- 参考图中的眼睛形状
- 眉毛与眼睛之间的关系
- 鼻子与嘴唇比例
- 肤色
- 发型轮廓
- 发长和发量特征
- 明显饰品
- 整体可识别度

---

## 4.3 视觉材质

核心风格：

```text
adult real-life Y2K jelly sticker style
translucent jelly bubbles
restrained gel edges
subtle pearlescent highlights
small amount of chrome graphics
clean polished digital portrait
high contrast text areas
soft white sticker outline
extremely thin gray outer border
tight light shadow
```

果冻高光必须受到限制：

```text
Gel highlights must not cover, replace, blur, recolor, or distort:
- eyes;
- eyebrows;
- nose;
- lips;
- facial contours;
- skin tone;
- hairstyle outline;
- prominent accessories.
```

禁止：

- 彩虹光污染脸部
- 过度反光
- 镭射高光覆盖五官
- 皮肤被染成彩色
- 过度塑料感
- 过度磨皮
- 脸部变成卡通或动漫风
- 人物被幼儿化

---

# 5. 宫格布局规则

## 5.1 3×3布局

适合9枚核心表情：

```text
Use a clean 3×3 grid.
Create 9 equally distributed sticker cells.
Maintain generous white space between stickers.
Do not draw grid frames.
Do not allow bubbles or limbs to cross cell boundaries.
```

## 5.2 4×4布局

适合16枚完整主题表情：

```text
Use a clean 4×4 grid.
Create 16 equally distributed sticker cells.
Each cell contains one independent sticker.
Keep every sticker completely inside its own cell.
```

## 5.3 5×5布局

适合25枚高密度聊天表情：

```text
Use a clean 5×5 grid.
Create 25 compact but readable sticker cells.
Simplify gestures and text to preserve clarity.
Do not overcrowd the canvas.
```

如果用户指定了宫格数量，必须根据宫格自动计算贴纸数量：

```text
3×3 = 9 stickers
4×4 = 16 stickers
5×5 = 25 stickers
```

---

# 6. 贴纸结构规则

每一枚贴纸必须由以下部分组成：

```text
1. Character portrait
2. Facial expression
3. Body pose
4. Hand gesture
5. Speech bubble or graphic element
6. Exact one-line text
7. White sticker outline
8. Thin gray outer border or tight light shadow
```

人物和气泡必须共同形成一个完整闭合的贴纸轮廓：

```text
The character and speech bubble must visually form one complete closed sticker shape.
Each sticker must be independently cuttable.
No open fragments.
No disconnected floating bubbles.
No detached hands or decorations.
```

气泡尾巴规则：

```text
Every bubble tail must clearly point to the corresponding character.
Bubble tails must not point to another sticker.
Bubble tails must not cross cell boundaries.
Bubble tails must not overlap neighboring stickers.
```

---

# 7. 文字规则

文字是表情包的核心内容，必须严格执行：

```text
- one line per bubble;
- exact wording;
- no added punctuation;
- no quotation marks;
- no emoji symbols;
- no extra captions;
- no English letters unless explicitly requested;
- no line breaks;
- no repeated characters;
- no garbled characters;
- no missing characters;
- no decorative characters replacing Chinese characters.
```

文字必须：

- 完整位于气泡内部
- 与背景形成高对比
- 不贴边
- 不被高光遮挡
- 不与人物头发、手部或装饰重叠
- 与动作和情绪一致

如果用户提供了固定文案，必须逐字使用，不得擅自修改。

如果用户没有提供文案，应自动生成短句，每条建议为2至8个汉字。

---

# 8. 自动文案生成规则

## 8.1 上班主题

推荐文案：

```text
收到马上办
这就处理
马上同步
我先看看
会议开始了
正在加班
终于下班
需求变了
进度来了
先忙工作
老板来了
马上完成
让我缓缓
今天不摸鱼
已读秒回
这波能做
```

## 8.2 外卖主题

推荐文案：

```text
外卖到了
我先吃一口
饿得不行
今天吃什么
马上送达
真的好吃
这家可以
多加一份
少放辣椒
骑手辛苦了
干饭时间
还没送到吗
这波满足
下次还点
汤汁绝了
开吃啦
```

## 8.3 可爱主题

推荐文案：

```text
好哒
收到啦
谢谢你呀
抱抱你
早安呀
晚安哦
我来啦
好喜欢
拜托拜托
辛苦啦
你最好了
不要生气
在想你
给你比心
开心一下
陪着你
```

## 8.4 搞怪主题

推荐文案：

```text
真的假的
我裂开了
先让我缓缓
你礼貌吗
怎么又是我
当我没说
这合理吗
笑不活了
我不理解
救命啊
尴尬住了
别太离谱
我直接沉默
好家伙
你继续说
人麻了
```

## 8.5 恋爱主题

推荐文案：

```text
想你啦
抱紧我
我在等你
晚安宝贝
收到爱意
只看着你
陪你到晚
不要难过
给你拥抱
你最重要
今天也爱你
我来哄你
在你身边
记得想我
见面吗
好喜欢你
```

## 8.6 社恐主题

推荐文案：

```text
先不用了
我有点慌
可以不说吗
让我躲会儿
我不太会
线上可以
改天再约
我先观察
不敢开口
保持安静
人好多啊
我先撤了
需要缓缓
别看我
我听着呢
下次一定
```

---

# 9. 情绪动作匹配规则

每个文案必须匹配清晰的情绪和动作。

## 正向表达

适合：

- 明亮眼神
- 自信微笑
- 竖起大拇指
- 比心
- 挥手
- 双手合十
- 轻轻点头
- 手放胸口

## 疑惑表达

适合：

- 眉毛抬高
- 头部轻微歪斜
- 双手摊开
- 一只手扶下巴
- 眼睛睁大
- 嘴唇微张

## 震惊表达

适合：

- 双眼睁大
- 头部后仰
- 双手略微抬起
- 身体后倾
- 嘴巴微张

## 拒绝表达

适合：

- 眉头略皱
- 一只手向外推
- 手掌朝外
- 轻微摇头
- 身体略微后撤

## 崩溃表达

适合：

- 眉毛向内收拢
- 眼神疲惫
- 肩膀下垂
- 双手抱头
- 身体前倾
- 头部低下

## 鼓励表达

适合：

- 眼睛明亮
- 嘴角上扬
- 拳头靠近胸口
- 一只手向前挥动
- 身体向前倾
- 配合少量速度线

动作不得与文字语义冲突。

---

# 10. 主题风格配置

## 10.1 上班主题风格

```text
Color palette:
blue, cyan, lavender, white, silver, soft gray

Graphic elements:
tiny laptop icon, coffee, calendar, clock, document, minimal Chrome lines

Mood:
fast-paced, practical, relatable, slightly humorous
```

## 10.2 外卖主题风格

```text
Color palette:
orange, tomato red, cream, yellow, green, transparent jelly

Graphic elements:
takeout box, chopsticks, spoon, phone, small food symbols

Mood:
hungry, excited, satisfied, impatient, humorous
```

## 10.3 可爱主题风格

```text
Color palette:
pink, lilac, baby blue, peach, cream, mint

Graphic elements:
small hearts, stars, bows, tiny sparkles, restrained pearlescent shapes

Mood:
warm, affectionate, friendly, cute but adult
```

## 10.4 搞怪主题风格

```text
Color palette:
electric blue, lime, yellow, hot pink, orange, violet

Graphic elements:
small speed lines, question marks only when explicitly part of the design,
minimal comic accents, tiny Chrome shapes

Mood:
surprised, absurd, humorous, energetic
```

---

# 11. 完整生成提示词模板

生成图片时，将以下内容与用户需求合并：

```text
Create a complete [GRID] sticker sheet containing [NUMBER] individual adult real-life social reaction emoji stickers.

Use the uploaded reference image as the sole identity source for Person A. Preserve Person A’s recognizable identity across every sticker, including facial proportions, face shape, eyebrow and eye relationship, eye shape, nose and lip proportions, skin tone, apparent adult age, hairstyle outline, hair length, hair volume, and prominent accessories.

The same person must appear in every cell. Do not create identity drift, age changes, hairstyle changes, face replacement, different ethnicity, different gender, childlike features, anime transformation, or unrelated characters.

Theme: [THEME]
Usage scenario: [SCENARIO]
Visual style: adult real-life Y2K jelly-textured sticker design.

Use chest-up portraits with expressive but anatomically natural facial expressions and gestures. Each cell should contain one independent sticker with one emotion, one matching action, one speech bubble, and one exact one-line text.

Use translucent jelly bubbles with restrained gel edges, subtle pearlescent highlights, and a small amount of chrome graphics. Keep high-contrast solid-color areas inside each bubble for text clarity. Gel highlights must not cover or alter the face, eyes, eyebrows, nose, lips, skin tone, or hairstyle.

Every bubble tail must accurately point toward its corresponding character. The character and bubble must form one complete closed sticker outline. Add a clean white sticker border and an extremely thin gray external border or tight light shadow.

Arrange the stickers in a clean [GRID] grid without drawing grid frames. Keep generous white space between cells. No sticker may cross into another cell. No overlapping, cropping, disconnected components, or floating elements.

Canvas must be pure white #FFFFFF. No gradients, textures, scenic backgrounds, rooms, streets, furniture, light spots, watermarks, logos, brand elements, or decorative clutter.

Render the following exact one-line texts, one per sticker:

[TEXT LIST]

Make every action semantically match its corresponding text. Ensure readable Chinese typography, correct character order, no typos, no garbled symbols, no added punctuation, no repeated characters, and no extra text.

Negative prompt:
identity drift, different person, childlike face, teenager, anime character, cartoon-only character, altered facial proportions, changed skin tone, changed hairstyle, distorted face, gel highlights covering the face, iridescent face pollution, extra characters, duplicate person, extra arms, extra hands, extra fingers, missing fingers, fused fingers, malformed hands, impossible joints, disconnected body parts, floating limbs, wrong gesture, mismatched emotion, wrong speech bubble tail, unreadable text, Chinese typo, garbled Chinese, broken Chinese characters, multiple lines, extra punctuation, stickers overlapping, bubbles crossing grid boundaries, cropped stickers, grid frames, colored background, gradient, texture, light spots, scenery, watermark, logo, brand name, signature.
```

---

# 12. 4×4示例调用

```text
请生成一套4×4的成人真人Y2K果冻质感上班表情包，共16枚。

使用上传的参考人物照片作为唯一身份来源。所有贴纸中的人物必须保持相同的脸型、眉眼关系、鼻唇比例、肤色、成年年龄、长发轮廓和显著耳饰。

主题：上班与职场社交
场景：工作群聊天、项目沟通、会议、加班、摸鱼和下班

每个格子制作一枚独立胸像贴纸，使用半透明果冻气泡、少量珍珠高光和少量银色Chrome图形。每个气泡内部使用高对比纯色区域，保证中文清晰。每个气泡尾巴准确指向对应人物。人物和气泡共同形成完整闭合轮廓，外部使用白色描边和极细灰色边缘。

16条文字必须逐字准确显示，每条气泡只允许一行文字：

收到马上办
这就处理
马上同步
我先看看
会议开始了
正在加班
终于下班
需求变了
进度来了
先忙工作
老板来了
马上完成
让我缓缓
今天不摸鱼
已读秒回
这波能做

动作必须与文字含义匹配：

1. 自信点头，手指向电脑，表达马上处理。
2. 眼神坚定，快速打字。
3. 一只手做同步确认手势。
4. 一只手扶下巴，认真观察。
5. 举手示意会议开始。
6. 眼神疲惫，双手抱住咖啡。
7. 开心挥手，表现终于下班。
8. 惊讶皱眉，双手摊开。
9. 一只手展示进度文件。
10. 专注工作，轻轻挥手表示暂时忙碌。
11. 夸张回头，表现发现老板。
12. 竖起大拇指并露出自信笑容。
13. 双手扶头，肩膀下垂。
14. 轻松微笑并把手机放到一旁。
15. 举起手机，做出快速回复动作。
16. 自信向前挥拳，表示任务可行。

画布必须为纯白色#FFFFFF，无背景场景、渐变、纹理、光斑、网格框线、水印、品牌元素。贴纸之间不得重叠，不得越过格子边界，不得裁切。禁止身份漂移、幼态化、脸部彩虹反光、额外人物、额外肢体、手指错误、乱码和错别字。
```

---

# 13. 自动生成流程

执行本 Skill 时，按照以下顺序工作：

## 第一步：解析需求

识别用户提供的：

- 主题
- 宫格数量
- 贴纸数量
- 人物数量
- 视觉风格
- 语言
- 固定文字
- 参考图中的人物特征
- 特殊禁用项

## 第二步：确定默认值

如果用户没有指定：

```text
宫格：4×4
数量：16枚
人物：单人
主题：日常社交反应
背景：纯白#FFFFFF
材质：Y2K果冻
文字：自动生成
```

## 第三步：生成贴纸清单

为每一格确定：

```text
编号
文字
情绪
面部表情
头部姿态
身体姿态
手部动作
可选道具
气泡颜色
气泡形状
装饰元素
```

## 第四步：检查语义匹配

逐个检查：

- 文案是否表达清晰
- 动作是否符合文案
- 表情是否符合情绪
- 气泡尾巴是否指向人物
- 是否存在重复动作
- 是否存在相互矛盾的情绪

## 第五步：生成统一画面

将人物身份规则、材质规则、宫格规则、文字规则和负面提示词合并为最终图像生成提示词。

## 第六步：执行质量检查

生成后重点检查：

```text
- 是否为指定宫格数量；
- 是否每格都有独立贴纸；
- 是否人物身份一致；
- 是否保留参考人物主要特征；
- 是否存在额外人物；
- 是否存在多余肢体；
- 是否存在手指错误；
- 是否文字准确；
- 是否文字为单行；
- 是否存在乱码；
- 是否气泡遮挡面部；
- 是否贴纸互相重叠；
- 是否出现裁切；
- 是否出现网格线；
- 是否背景为纯白；
- 是否存在水印或品牌元素；
- 是否动作与文字匹配。
```

---

# 14. 最终负面约束

以下内容必须始终加入最终提示词：

```text
No identity drift.
No facial feature replacement.
No age change.
No childlike appearance.
No anime transformation.
No skin tone change.
No gel highlights on facial features.
No iridescent pollution on the face.
No extra characters.
No redundant limbs.
No malformed hands.
No extra fingers.
No missing fingers.
No duplicated objects.
No text errors.
No Chinese typos.
No garbled text.
No multiple text lines.
No extra punctuation.
No text outside the bubbles.
No bubbles crossing cell boundaries.
No sticker overlap.
No cropping.
No grid frames.
No scenic background.
No gradient background.
No texture.
No light spots.
No watermark.
No logo.
No brand elements.
```

---

# 15. 输出标准

最终生成的表情包应符合：

```text
Format:
- one complete sticker sheet;
- clean grid composition;
- each sticker independently recognizable;
- unified character identity;
- readable text;
- consistent visual material;
- pure white background;
- no unwanted elements.

Visual result:
- adult;
- real-life;
- expressive;
- polished;
- clean;
- suitable for messaging;
- suitable for sticker cropping;
- consistent across the entire sheet.
```

# 16. 快速指令示例

用户只需输入：

```text
用这张照片的人物，生成4×4上班表情包，文案自动生成，风格要成人真人Y2K果冻感，保留长发和耳饰，白色背景。
```

或：

```text
用参考图人物生成3×3外卖主题表情包，文字分别是：
外卖到了、饿得不行、我先吃一口、今天吃什么、这家可以、真的好吃、少放辣椒、干饭时间、下次还点。
```

或：

```text
生成5×5搞怪社交表情包，保持参考人物身份不变，自动设计25个动作和短句，中文必须清晰无错字。
```

---

# 17. 重要执行原则

```text
人物身份固定，主题内容可变。
视觉材质统一，动作表情可变。
宫格结构固定，文字数量可变。
每枚贴纸独立闭合，不能互相干扰。
文字必须准确，动作必须匹配。
果冻高光只能装饰，不能改变人物。
```
```

使用时，建议将文件命名为：

```text
SKILL.md
```

如果你的工具要求特定目录结构，可以使用：

```text
universal-real-life-emoji-sticker-sheet/
└── SKILL.md
```
