# 8-bit Pixel Art

[English](README.md) · **简体中文** · [日本語](README.ja.md)

将自然语言想法或上传的照片转化为克制的 8-bit 像素编辑视觉。`$8bit-pixel-art` 会提炼源图中最重要的视觉关系，用少量粗颗粒像素块重新组织画面，并保留有意留白，而不是简单地套用全图像素滤镜。

默认效果为竖版 3:5 构图：干净纸面上的柔边像素主体。对于必须依赖连续场景才能成立的素材，也可以使用有意为之的全画幅像素构图。

## 使用场景

`8bit-pixel-art` 是图像生成技能，不只是提示词撰写助手。它既能从想法创作原创像素编辑视觉，也能重新诠释上传图片，同时保留关键结构的可识别性。

- **个人图像** - 壁纸、手账配图、社交媒体图片与安静的视觉实验。
- **编辑与出版** - 文章封面、新闻通讯、zine、文化内容与活动传播图。
- **概念研究** - 从情绪、场景、物件或记忆中提炼一个视觉关系。
- **照片转换** - 将风景、建筑、人物和旅行照片转化为粗颗粒、忠于源图的像素构图。

## 概览

| | |
| --- | --- |
| 调用方式 | `$8bit-pixel-art` |
| 模式 | `create` 用于想法；`fuse` 用于上传图片 |
| 接受输入 | 自然语言简介、精确文案、位置要求、源照片和视觉参考 |
| 返回内容 | 生成位图、最终提示词与简短制作说明 |
| 默认格式 | 竖版 3:5；明确要求其他比例时会适配 |
| 默认行为 | 生成完成图像并返回最终提示词 |

## 三种开始方式

用日常语言描述一张原创视觉：

```text
$8bit-pixel-art create 一艘小船在黄昏湖面穿行的安静蓝色研究图
```

上传图片并要求忠于源图的转换：

```text
$8bit-pixel-art fuse 将这张照片转换为稀疏的 8-bit 像素编辑视觉
```

附上照片，并给出精确文案与位置要求：

```text
$8bit-pixel-art fuse 将图片转换成像素风，并在空白处添加一段小字“Under The Tree”
```

## 自然语言生图

`create` 会将文字化的美术方向转化为完成的像素编辑视觉。以下示例展示了如何在同一条请求中指定主体、位置、留白和精确文字。

<table>
  <tr>
    <td width="50%"><img src="examples/00-midnight-train-create.png" alt="左侧的午夜像素列车，右侧由细像素轨道承载 Midnight Train 文字"></td>
    <td width="50%"><img src="examples/00-twilight-jungle-create.png" alt="右下角的日暮像素森林，包含篝火、上升的像素烟雾与 Twilight Jungle 文字"></td>
  </tr>
  <tr>
    <td><strong>01 · Midnight Train</strong><br>用户提示词：<code>创作一张夜行列车的稀疏像素编辑视觉，生成在左侧（可以是居中或左下角），然后在右侧空白处用一条像素轨道（一条细线）承载这一段文字：“Midnight Train”</code>。</td>
    <td><strong>02 · Twilight Jungle</strong><br>用户提示词：<code>创作一张日暮森林像素图，生成右下角和下方，然后在所生成图片地块的左侧（距离右侧的树要有一定的距离）有一个小篝火冒着像素粒子烟雾，烟雾上升之后承接着一段小字：“Twilight Jungle”</code>。</td>
  </tr>
</table>

## 图片转换

常规转换会保留少量大形体与源图色彩关系，再把它们处理成干净底色上的粗像素块。

<table>
  <tr>
    <td width="25%"><img src="examples/01-lake-mountains-original.png" alt="湖泊与雪山原始照片"></td>
    <td width="25%"><img src="examples/01-lake-mountains-pixel.png" alt="湖泊与雪山的 8-bit 像素编辑视觉"></td>
    <td width="25%"><img src="examples/02-riverside-original.png" alt="河畔城市原始照片"></td>
    <td width="25%"><img src="examples/02-riverside-pixel.png" alt="河畔城市的 8-bit 像素编辑视觉"></td>
  </tr>
  <tr>
    <td colspan="2"><strong>01 · 湖泊与群山</strong><br><strong>原图 -> 像素结果。</strong> 湖水、延展山脊、暖色湖岸与小船被提炼为大面积明度带和阶梯形状。</td>
    <td colspan="2"><strong>02 · 河畔城市</strong><br><strong>原图 -> 像素结果。</strong> 河道、桥梁、树木体块和远山仍然清晰，但不再复刻整张照片。</td>
  </tr>
</table>

## 定向文字排版

只有在用户要求时才添加文字。请给出精确文本，并说明它位于留白处；构图会为文字预留空间，而不是在最后随意附加。

<table>
  <tr>
    <td width="25%"><img src="examples/03-under-the-tree-original.png" alt="两人坐在湖边树下的原始照片"></td>
    <td width="25%"><img src="examples/03-under-the-tree-pixel.png" alt="带有 Under The Tree 文字的像素结果"></td>
    <td width="25%"><img src="examples/04-golden-mountain-original.png" alt="被阳光照亮的山峰原始照片"></td>
    <td width="25%"><img src="examples/04-golden-mountain-pixel.png" alt="带有 Sunlight Hitting The Golden Mountain 文字的像素结果"></td>
  </tr>
  <tr>
    <td colspan="2"><strong>03 · Under The Tree</strong><br><strong>原图 -> 像素结果。</strong> 用户输入：<code>将图片转换成像素风，并在空白处添加一段小字“Under The Tree”</code>。</td>
    <td colspan="2"><strong>04 · Sunlight Hitting The Golden Mountain</strong><br><strong>原图 -> 像素结果。</strong> 用户输入：<code>将图片转换成像素风，并在空白处添加一段小字“Sunlight Hitting The Golden Mountain”</code>。</td>
  </tr>
</table>

## 决定结果的因素

- **源图优先的抽象** - 保留主体、最大体块、方向轴线、节奏和色彩角色；舍弃无关表面细节。
- **粗颗粒像素标记** - 使用清晰放大的块、阶梯轮廓、分段色带和不规则像素簇，不做精细描边或抗锯齿。
- **有意识的留白** - 柔边纸面模式通常保留 70-90% 的空白，像素主体一般占画面 8-18%。
- **自适应构图** - 优先服从明确的位置要求；否则依据源图的视觉重心和有效留白安排。
- **两种边界模式** - 可分离主体使用柔边内嵌像素簇；必须保持连续空间的风景或场景使用全画幅。
- **受控文字** - 主题不会自动变成标题。精确文案、位置、日期、标签和其他可见信息只在提供后使用。

## 从简介到图像

1. **理解意图** - 确认主体、源图关系、要求的文字、位置、色彩方向和用途。
2. **选择边界模式** - 可独立的主体使用柔边纸面模式；连续景观在理由充分时使用全画幅。
3. **提炼并构图** - 保留一个主导关系和不超过少量辅助线索；先决定留白底色再渲染。
4. **编写提示词** - 明确保留特征、像素标记系统、色彩角色、文字白名单、构图，以及拒绝滤镜和硬矩形面板的限制。
5. **生成并检查** - 检查源图识别度、像素尺度、层级、留白、所需文字可读性和多余视觉元素。
6. **返回制作配方** - 提供图像、最终提示词与简短制作说明。

## 安装

将仓库克隆到 Codex 技能目录：

```bash
git clone https://github.com/TwentyfiveBTea/8bit-pixel-art.git \
  ~/.codex/skills/8bit-pixel-art
```

如果技能没有立即出现，请重启 Codex。更新已有安装：

```bash
git -C ~/.codex/skills/8bit-pixel-art pull
```

## 在 Codex 中使用

从简短描述创作新图：

```text
使用 $8bit-pixel-art 创作一张夜行列车的稀疏像素编辑视觉。
```

转换图片并保留可识别关系：

```text
使用 $8bit-pixel-art 将这张照片转换为 8-bit 像素编辑视觉。
保留桥梁、河道走向和深色树木体块。
```

要求在干净留白处出现精确文字：

```text
使用 $8bit-pixel-art 将图片转换成像素风，
并在空白处添加一段小字“Sunlight Hitting The Golden Mountain”。
```

## 文字与事实信息

技能会区分**主题**和获准出现在图像中的文字。关于山峰的请求，不会自动允许添加 `MOUNTAIN` 标题、译文、日期、签名或装饰性字符。文字重要时，请提供精确内容和位置。

图像模型仍可能扭曲文字。技能会检查可见文字，并在发现错误或未获准文案时进行一次针对性修正。较长、具有法律风险或对品牌至关重要的文字，建议在生成图像后使用专业排版工具添加。

## 仓库结构

```text
8bit-pixel-art/
├── SKILL.md                 # 完整工作流与视觉规则
├── agents/openai.yaml       # Codex 技能列表元数据
├── examples/                # 本文档展示的图片
├── README.md                # 英文文档（默认）
├── README.zh-CN.md          # 简体中文文档
└── README.ja.md             # 日文文档
```
