# 8-bit Pixel Art

**English** · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

Turn a natural-language idea or an uploaded photo into a restrained 8-bit pixel editorial. `$8bit-pixel-art` distills the source into a small set of coarse pixel masses, preserves the visual relationship that matters, and gives the result intentional blank space instead of applying a uniform pixel filter.

The default look is a vertical 3:5 composition with a clean paper field and a soft-edged pixel cluster. When the source depends on continuous scenery, it can instead use an intentional edge-to-edge pixel composition.

## Use cases

`8bit-pixel-art` is an image-generation skill, not merely a prompt-writing helper. It can create an original pixel editorial from an idea or reinterpret an uploaded image while keeping its important structure recognizable.

- **Personal images** - wallpapers, journal visuals, social posts, and quiet visual experiments.
- **Editorial and publishing** - article covers, newsletters, zines, cultural content, and campaign imagery.
- **Concept studies** - a single visual relationship distilled from a mood, scene, object, or memory.
- **Photo transformation** - landscapes, architecture, people, and travel images translated into coarse, source-aware pixel compositions.

## At a glance

| | |
| --- | --- |
| Invoke with | `$8bit-pixel-art` |
| Modes | `create` for an idea; `fuse` for an uploaded image |
| Accepts | Natural-language briefs, exact copy, placement directions, source photos, and visual references |
| Returns | Generated bitmap, final prompt, and a compact production note |
| Default format | Portrait 3:5, adapted when another ratio is explicitly requested |
| Default behavior | Generates a finished image and returns the final prompt |

## Three ways to begin

Describe an original visual in ordinary language:

```text
$8bit-pixel-art create a quiet blue study of a boat crossing a lake at dusk
```

Upload an image and ask for a source-aware transformation:

```text
$8bit-pixel-art fuse this photo into a sparse 8-bit pixel editorial
```

Attach a photo with exact copy and placement requirements:

```text
$8bit-pixel-art fuse this photo into a pixel style image.
Add the exact small text "Under The Tree" in the blank area.
```

## Natural-language image generation

`create` turns a textual art direction into a finished pixel editorial. These examples show how a subject, its position, the blank field, and exact typography can be specified in the same request.

<table>
  <tr>
    <td width="50%"><img src="examples/00-midnight-train-create.png" alt="A midnight pixel train on the left with the text Midnight Train carried by a thin pixel rail"></td>
    <td width="50%"><img src="examples/00-twilight-jungle-create.png" alt="A twilight pixel forest at the lower right with a campfire, rising pixel smoke, and the text Twilight Jungle"></td>
  </tr>
  <tr>
    <td><strong>01 · Midnight Train</strong><br>User prompt: <code>创作一张夜行列车的稀疏像素编辑视觉，生成在左侧（可以是居中或左下角），然后在右侧空白处用一条像素轨道（一条细线）承载这一段文字：“Midnight Train”</code>.</td>
    <td><strong>02 · Twilight Jungle</strong><br>User prompt: <code>创作一张日暮森林像素图，生成右下角和下方，然后在所生成图片地块的左侧（距离右侧的树要有一定的距离）有一个小篝火冒着像素粒子烟雾，烟雾上升之后承接着一段小字：“Twilight Jungle”</code>.</td>
  </tr>
</table>

## Photo transformations

The normal conversion preserves a small number of large forms and the source palette, then turns them into coarse pixel blocks on a clean field.

<table>
  <tr>
    <td width="25%"><img src="examples/01-lake-mountains-original.png" alt="Original lake and snow mountain photograph"></td>
    <td width="25%"><img src="examples/01-lake-mountains-pixel.png" alt="Lake and snow mountain rendered as an 8-bit pixel editorial"></td>
    <td width="25%"><img src="examples/02-riverside-original.png" alt="Original riverside city photograph"></td>
    <td width="25%"><img src="examples/02-riverside-pixel.png" alt="Riverside city rendered as an 8-bit pixel editorial"></td>
  </tr>
  <tr>
    <td colspan="2"><strong>01 · Lake and mountains</strong><br><strong>Original photo -> pixel result.</strong> The water, long ridgeline, warm shore, and small boat are reduced to broad value bands and stepped shapes.</td>
    <td colspan="2"><strong>02 · Riverside city</strong><br><strong>Original photo -> pixel result.</strong> The river corridor, bridge, tree masses, and distant mountains remain readable without reproducing the full photograph.</td>
  </tr>
</table>

## Directed text placement

Text is added only when requested. Keep the wording exact and specify that it belongs in the blank area; the composition reserves space for it rather than treating it as an afterthought.

<table>
  <tr>
    <td width="25%"><img src="examples/03-under-the-tree-original.png" alt="Original photograph of two people sitting under a tree by a lake"></td>
    <td width="25%"><img src="examples/03-under-the-tree-pixel.png" alt="Pixel result with the text Under The Tree"></td>
    <td width="25%"><img src="examples/04-golden-mountain-original.png" alt="Original photograph of a sunlit mountain"></td>
    <td width="25%"><img src="examples/04-golden-mountain-pixel.png" alt="Pixel result with the text Sunlight Hitting The Golden Mountain"></td>
  </tr>
  <tr>
    <td colspan="2"><strong>03 · Under The Tree</strong><br><strong>Original photo -> pixel result.</strong> User input: <code>将图片转换成像素风，并在空白处添加一段小字“Under The Tree”</code>.</td>
    <td colspan="2"><strong>04 · Sunlight Hitting The Golden Mountain</strong><br><strong>Original photo -> pixel result.</strong> User input: <code>将图片转换成像素风，并在空白处添加一段小字“Sunlight Hitting The Golden Mountain”</code>.</td>
  </tr>
</table>

## What shapes the result

- **Source-first abstraction** - retain the anchor, largest masses, axes, rhythm, and color roles; discard incidental surface detail.
- **Coarse pixel marks** - use crisp, enlarged blocks, stepped silhouettes, segmented bands, and irregular clusters rather than fine tracing or anti-aliasing.
- **Deliberate blank space** - soft-edged paper mode normally leaves 70-90% of the canvas empty, with the pixel cluster usually occupying 8-18%.
- **Adaptive composition** - follow an explicit placement request first; otherwise use the source's visual weight and useful negative space.
- **Two boundary modes** - use a soft-edged, inset cluster for isolatable subjects, or full bleed for landscapes and scenes that require continuous space.
- **Controlled text** - themes do not become titles automatically. Exact copy, placement, dates, labels, and other visible details are used only when supplied.

## From brief to image

1. **Read the intent** - identify the subject, source relationship, requested copy, placement, palette direction, and intended use.
2. **Choose a boundary mode** - select soft-edged paper mode for an isolated anchor or justified full bleed for continuous scenery.
3. **Distill and compose** - keep one dominant relationship and no more than a few supporting cues; choose the blank field before rendering.
4. **Compile the prompt** - state retained features, pixel mark system, color roles, text allowlist, composition, and exclusions against filters or hard panels.
5. **Generate and inspect** - check source fidelity, pixel scale, hierarchy, blank space, readable requested text, and unrequested visual clutter.
6. **Return the working recipe** - provide the image, final prompt, and concise production note.

## Installation

Clone the repository into the Codex skills directory:

```bash
git clone https://github.com/TwentyfiveBTea/8bit-pixel-art.git \
  ~/.codex/skills/8bit-pixel-art
```

Restart Codex if the skill does not appear immediately. To update an existing installation:

```bash
git -C ~/.codex/skills/8bit-pixel-art pull
```

## Use it in Codex

Create a new image from a short brief:

```text
Use $8bit-pixel-art to create a sparse pixel editorial of a night train.
```

Transform an image while preserving its recognizable relationship:

```text
Use $8bit-pixel-art to transform this photo into an 8-bit pixel editorial.
Keep the bridge, river path, and dark tree masses recognizable.
```

Request exact text in the clean field:

```text
Use $8bit-pixel-art to transform this photo into a pixel style image.
Place the exact small text "Sunlight Hitting The Golden Mountain" in the blank area.
```

## Text and factual details

The skill separates a **theme** from approved in-image copy. A request about a mountain does not automatically authorize a `MOUNTAIN` title, a translation, a date, a signature, or decorative characters. Supply exact wording and a location whenever typography matters.

Image models can still distort lettering. The skill checks visible text and makes one focused correction when it finds malformed or unapproved copy. For long, legally sensitive, or brand-critical text, add final typography in a dedicated layout tool after generating the artwork.

## Repository map

```text
8bit-pixel-art/
├── SKILL.md                 # Complete workflow and visual rules
├── agents/openai.yaml       # Codex skill-list metadata
├── examples/                # Images shown in this documentation
├── README.md                # English documentation (default)
├── README.zh-CN.md          # Simplified Chinese documentation
└── README.ja.md             # Japanese documentation
```
