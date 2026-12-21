# FANTASY Minimal Magazine

**FANTASY / 梵想美学 · 文化海报与编辑设计**

读懂照片后提取局部、删减信息，以留白、小字与有语义的结构线形成安静的编辑页面。

**[快速开始](#start)** · **[下载与安装](#install)** · **[完整规则](SKILL.md)** · **[全部视觉 Skills](https://github.com/dacnay816y62-hub?tab=repositories)**

| 视觉示例 01 | 视觉示例 02 |
| :---: | :---: |
| ![FANTASY Minimal Magazine · 示例 1](examples/02-street-split-narrative.png) | ![FANTASY Minimal Magazine · 示例 2](examples/03-material-study.png) |

<a id="start"></a>

## 一分钟开始

| 你提供 | 这套 Skill 组织的交付 |
| --- | --- |
| 一张照片、空间、物件或已有图像 | 3:4 极简编辑海报，文字来自图像内容 |

```text
用 $fantasy-minimal-magazine 把这张照片做成安静的 3:4 编辑海报。保留最有意义的局部，选择 Split Narrative，大面积留白，只留一处深红信号色。
```

**生成说明：** Skill 组织设计判断、提示词与执行流程；图片由当前环境中可用的图像工具生成或编辑。示例用于理解视觉方向，具体来源以本仓库记录为准，不能据此保证每次得到相同效果。

<a id="install"></a>

## 下载与安装

**[下载当前分支 ZIP](https://github.com/dacnay816y62-hub/FANTASY-Minimal-Magazine/archive/refs/heads/main.zip)** · **[阅读 Skill 规则](SKILL.md)**

1. 下载并解压仓库。
2. 将仓库根目录（包含 `SKILL.md`）放入当前助手支持的技能目录。
3. 安装文件夹命名为 **`fantasy-minimal-magazine`**，确保入口是 `fantasy-minimal-magazine/SKILL.md`。
4. 在支持技能调用的会话中使用 **`$fantasy-minimal-magazine`**。如果列表未刷新，新开一个任务。

Codex CLI / IDE 的用户级目录是 `~/.agents/skills/`，项目级目录是 `.agents/skills/`；Windows 用户目录可写为 `%USERPROFILE%\.agents\skills\`。以 [OpenAI 官方安装说明](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills) 为准。ChatGPT 与其他宿主请按各自的技能加载方式使用。

仓库名与调用名可能不同，以上以 `SKILL.md` 中的名称为准。安装不包含图像服务、账户或生成额度；实际出图取决于你使用的环境。

---

## 适合谁

- 第一次使用图像类 Codex skill 的新手
- 想把照片做成杂志页、档案页、视觉研究页的人
- 不想要电商海报、社交媒体卡片或大标题模板的人
- 想学习「图片内容如何决定版式」的人

## 三分钟上手

### 1. 准备一张图片

可以是：

- 人像、街拍、旅行照片
- 建筑、室内、产品或器物
- 日常生活、桌面、街道、风景
- 一张已经生成过的图像

图片不需要先裁剪。让 skill 自己判断哪些部分值得保留。

### 2. 直接调用 skill

在 Codex 中输入：

```text
使用 $fantasy-minimal-magazine，把这张图片转译成一张安静的 3:4 FANTASY 极简编辑海报。
```

如果要更稳定地控制结果，可以补充三件事：

```text
使用 $fantasy-minimal-magazine。

主题：雨后的街道和一个经过的人。
希望保留：湿地反光、墙面阴影、人物与环境的距离。
方向：Split Narrative，黑白为主，保留一处深红色信号色。
文字：小号横排，使用与街道、光线和时间有关的档案文字。
```

### 3. 等待一轮图像生成

最终结果应该是一张独立的 3:4 海报，并且海报本身要有可见文字。文字应该来自图片内容，例如：

- `wet street / evening`
- `material study`
- `passing moment`
- `archive 08`
- `light on rough surfaces`

不要只写「高级感」「未来美学」「极致奢华」这类与图片无关的词。

## 它是怎么工作的

skill 使用五步流程：

```text
READ -> REDUCE -> TRANSLATE -> COMPOSE -> PUBLISH
```

### READ：先读图

先回答：

- 图片的主体是什么？
- 最有意义的局部是什么？
- 光线、材料、动作或情绪是什么？
- 哪些内容应该被删掉？

### REDUCE：删掉无关信息

不要默认完整展示原图。可以选择：

- 只保留一个局部
- 拆成 2-3 个碎片
- 转成黑白或低饱和
- 只保留一种原图颜色
- 把照片缩小成一个证据块
- 只留下纹理、轮廓、影子或符号

### TRANSLATE：把照片变成视觉材料

常见动作包括：

| 动作 | 适合情况 |
| --- | --- |
| `Crop` | 画面中有一个特别有意义的局部 |
| `Fragment` | 想把同一张照片拆成多个观察点 |
| `Monochrome` | 画面信息太多，需要安静下来 |
| `Selective Color` | 只保留一个与主题相关的颜色 |
| `Scale Isolation` | 想让小图像被大量留白包围 |
| `Graphic Reduction` | 想把照片转成点、线、框、编号或坐标 |

### COMPOSE：选择一个版式方向

不要同时使用很多版式。每次先选一个主策略：

- `Floating Fragment`：小碎片漂浮在大留白中
- `Offset Hero`：一张偏置的中等图像，文字与它保持距离
- `Path Composition`：用有语义的线建立阅读路线
- `Archive Block`：一块紧凑的信息岛，外部保持安静
- `Split Narrative`：同一张图拆成多个局部，形成叙事
- `Radical Reduction`：只留下很小的图像证据
- `Label Strip`：用标签条组织档案信息
- `Index Layout`：用编号、坐标或点阵组织多个片段

### PUBLISH：像出版物，而不是广告

合格的结果通常有：

- 60%-85% 的留白
- 小号、横向、内容驱动的文字
- 一个不固定位置的 `FANTASY` 签名
- 90% 中性色，最多一个信号色
- 一个可以解释清楚用途的结构线或编号

## 新手提示词模板

复制下面的模板，再替换方括号里的内容：

```text
使用 $fantasy-minimal-magazine，把上传的图片制作成一张完成度高的 3:4 FANTASY 极简编辑海报。

图片内容：[主体、场景、动作或物件]
关键细节：[最值得保留的 1-3 个局部]
视觉动作：[Crop / Fragment / Monochrome / Selective Color / Scale Isolation]
版式方向：[Floating Fragment / Offset Hero / Archive Block / Split Narrative]
文字模式：[Caption / Poetic Note / Editorial / Archive / Index]
信号色：[无 / 深红 / 暖橙 / 原图中的一种颜色]

要求：
- 大面积留白
- 图片只占画面的一小部分，除非内容确实需要更大比例
- 标题小号横排，不要巨型标题
- 文字必须来自图片内容
- 包含一个小而克制的 FANTASY 签名
- 最终只输出一张独立的 3:4 海报
- 不要做成社交媒体卡片、商业广告或固定模板
```

## 常见错误

### 结果太像普通海报

补充：

```text
请减少信息密度，保留更多空白，把图片当作出版物中的视觉证据，而不是满版主视觉。
```

### 文字很漂亮，但和图片无关

补充图片中的具体内容，例如：

```text
文字只能来自照片里的湿地、荧光灯、蔬菜摊、手部动作和夜间时间感。
```

### 版式过于居中

补充：

```text
使用 Asymmetric Balance，让图像偏向一侧，文字与图像保持有意识的距离。
```

### 线条像装饰

补充：

```text
只保留能连接图像局部、注释或编号的线。如果说不清线从哪里到哪里，就删除它。
```

## 交付前检查

- [ ] 是 3:4 的单张海报
- [ ] 有明显留白
- [ ] 原图被重新理解，而不是简单缩小
- [ ] 文字与图片内容有直接关系
- [ ] 文字是小号横排，不是巨型标题
- [ ] 只使用 1-2 个结构装置
- [ ] 至少有一个非标准动作，例如偏置、极小图、局部重复或异常留白
- [ ] 画面中有可见的 `FANTASY`
- [ ] 没有无意义英文、随机口号或复制来的品牌标志

## 示例图

### 01. Fragment + Texture

将人物照片拆成眼睛、耳朵、金属和衣料几个局部，使用低饱和黑白和极大留白。

![Fragment texture example](examples/01-fragment-texture.png)

### 02. Split Narrative

把街道、行人、电话杆和墙面阴影拆开，形成一条安静的经过路线。

![Split narrative example](examples/02-street-split-narrative.png)

### 03. Material Study

把衣料、皮革和褶皱变成材质研究页，文字只描述结构、触感和运动。

![Material study example](examples/03-material-study.png)

### 04. Path Composition

用一条与画面关系明确的路径线连接季节、石面和落叶，不使用随机装饰线。

![Path composition example](examples/04-season-path-composition.png)

### 05. Archive Block

把夜间菜市场压缩成一个偏置的黑白档案块，只保留湿地、灯光、蔬菜和一处暖色。

![Market archive example](examples/05-market-archive.png)

## 文件结构

```text
fantasy-minimal-magazine/
├─ README.md
├─ SKILL.md
├─ agents/
│  └─ openai.yaml
├─ references/
│  └─ full-rules.md
└─ examples/
   ├─ 01-fragment-texture.png
   ├─ 02-street-split-narrative.png
   ├─ 03-material-study.png
   ├─ 04-season-path-composition.png
   └─ 05-market-archive.png
```

核心规则见 [`SKILL.md`](SKILL.md)，完整视觉规则见 [`references/full-rules.md`](references/full-rules.md)。

## 输出说明

生成后的图片和导出文件请遵循当前工作区的输出位置规则，未指定时使用当前项目的专用输出子目录。

## FANTASY / 梵想美学

**让想象先被看见。** 将视觉判断与创作流程整理成可以继续使用的方法。

**[浏览全部视觉 Skills](https://github.com/dacnay816y62-hub?tab=repositories)** · [废片焕新 · Photo Revival](https://github.com/dacnay816y62-hub/photo-revival) · [东方文化编辑海报](https://github.com/dacnay816y62-hub/fantasy-dongfang-jianyuehaibao)
