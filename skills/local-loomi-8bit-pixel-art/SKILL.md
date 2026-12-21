---
name: 8bit-pixel-art
description: Create sparse abstract Instagram/editorial 8-bit pixel artwork from a natural-language brief, or distill an uploaded photo into either a soft-edged coarse-pixel subject cluster on a clean portrait paper field or an intentional edge-to-edge pixel composition when the source calls for full bleed. Use for `create` and `fuse`; prioritize dominant subjects, omit low-value detail, and never use a hard pasted panel, full-frame pixel filter, or comparison layout.
---

# Abstract 8-bit Instagram Pixel Editorial

Make the subject legible before making it literal. The visual language is quiet, sparse, and editorial: a vertical paper field, one small intentional visual territory, coarse pixel marks, and extensive untouched space. Treat a photo as information to analyze, not a surface to filter.

## Commands

```text
$8bit-pixel-art create <natural-language brief>
$8bit-pixel-art fuse <uploaded image> <instruction>
```

- `create` makes an original abstract pixel editorial artwork from text. It does not need to depict a complete scene.
- `fuse` uses the upload as the sole source for a distilled abstract pixel composition. Preserve a small original fragment only when explicitly requested; never let a photo area dominate the canvas.
- With an image and no explicit command, use `fuse`; with no image, use `create`.
- Treat vague requests such as `soft-toned pixel style` as a request for sparse abstract pixel editorial design, not a uniform pixel filter.

## Shared Aesthetic

### Deconstruct Before Drawing

Run this sequence internally:

`DECONSTRUCT -> SELECT -> DISTILL -> RECONSTRUCT`

Identify three to six source facts before generating anything:

- the anchor subject or relationship;
- the largest masses and their relative scale;
- one or two axes, curves, paths, or directional gestures;
- rhythm, repetition, intervals, overlap, density, and asymmetry;
- the source's useful opening or quiet direction;
- dominant, structural, neutral, and accent color roles.

Keep relationships and remove photographic surface detail. Do not trace, posterize, vectorize, or redraw every object. Remove tiny windows, leaves, vehicles, wires, texture, reflections, and incidental background noise unless one is essential to the chosen relationship. The finished image should read first as a sparse abstract composition and only then recall the source.

### Pixel Mark System

Choose one primary family and no more than two supporting families. Every mark must come from the brief or source image.

Primary families:

- flat coarse pixel masses;
- stepped silhouettes with broken edges;
- segmented pixel bars or paths;
- stacked horizontal or vertical bands;
- irregular clusters of square blocks;
- simplified planes for a distinctive architectural or object form.

Supporting families may be short structural lines, isolated blocks, compact dots, or one restrained accent. Vary intervals slightly; avoid regular grids, decorative symmetry, game UI, generic particles, and unrelated sprites.

Use a small logical canvas, normally 32-64 pixels on the shorter edge, then enlarge with nearest-neighbor scaling. Important final blocks are usually 12-32 output pixels wide. Use pixelation as a low-resolution visual blur: broad grouped value fields, incomplete contours, stepped erosion, and merged blocks should imply the subject without recording fine edges. Keep block edges crisp, but allow selective gaps and lost detail. Never use fine pixel tracing, one-pixel outlines, anti-aliasing, continuous gradients, photographic grain, or full-frame dithering.

### Color Distillation

Reduce the brief or photo to a compact role-based palette:

- one dominant field color;
- one dark structural color;
- one light or neutral role;
- one or two subject midtones;
- at most one small high-chroma accent.

Keep the source temperature and value hierarchy. Do not invent colors merely to fill space. Accents must be real source colors or explicitly requested.

## Canvas And Blank Editorial Space

Default to a portrait `3:5` canvas. Treat it as quiet paper before placing content. Across the whole final canvas, `70%-90%` must read as ordinary paper or clean blank space. The main visual cluster, including all meaningful pixel marks and any optional source fragment, should normally occupy only `8%-18%` of the canvas area and remain inset from every edge. `25%` is a hard maximum reserved for an explicitly requested larger subject, never the default.

“Blank space” is actual unpainted background, not a blurred or low-detail scene. It must contain no sky, clouds, terrain, road, buildings, plants, horizon, shadows, particles, pixel fragments, decorative texture, border, palette, or unrequested text.

Use one even, near-uniform matte field. The allowed default family is warm ivory, off-white, cool white, pale gray, or pale blue; another low-chroma color is acceptable only when the source or the user's instruction clearly justifies it. Choose the field by this priority order:

1. If the user specifies a background color, that choice overrides the default family. Use an exact named value or hex code unchanged; for a broad request such as `light blue`, choose a low-chroma shade that preserves readable contrast. Never silently replace a specified color with warm ivory.
2. In `fuse`, when no color is specified, inspect the upload's dominant temperature, value range, and subject edges. Select the member of the allowed family that gives the subject enough value/temperature separation while preserving the source mood. Do not sample a subject color so closely that the anchor disappears into the field. Record the chosen family and the contrast reason in the generation prompt; repeated warm ivory is a failure when cool white, pale gray, or pale blue would fit the source better.
3. In `create`, use the brief's stated palette or mood to make the same decision; use `#F3F0E8`-like warm ivory only as a fallback, not as a mandatory default.

Do not cycle through these colors mechanically, and do not let the background become a second palette role. Do not add paper grain, lighting variation, vignette, haze, fog, stains, or a fake material surface.

### Boundary And Bleed Modes

Choose the boundary mode before reconstructing the image. Do not force every upload into the same floating rectangle.

- **Soft-edged paper mode (default for a clear isolated subject):** keep the `8%-18%` cluster targets below. Break the perimeter with stepped erosion, irregular gaps, value-matched pixels, and a few sparse dissolving marks. Do not use a clean rectangular crop, a uniform sticker outline, a straight shared baseline, or one hard alpha boundary around the whole cluster.
- **Full-bleed source mode (allowed when justified):** use when the source is a composition whose meaning depends on continuous edge-to-edge space, such as a sea/sky horizon, panoramic mountain-and-water field, architectural corridor, or other broad atmospheric arrangement with no safely isolatable anchor. Extend the selected pixel fields to all four canvas edges, preserve the source's major directional structure, and let the content—not a paper frame—define the boundary. This is an intentional reinterpretation, not a uniform full-frame pixel filter: simplify to a few broad planes, remove incidental detail, and avoid adding a border or inset panel.

Full-bleed mode is also allowed when the user explicitly asks for `全屏`, `铺满`, `edge-to-edge`, or equivalent. If the user does not request it, justify it from the source's continuous composition and state that reason in the prompt. Never mix modes by placing a hard-edged full-bleed rectangle on a paper field.

Choose one content territory before drawing. It is an intentional area of activity, not a post-hoc hole cut out of a full scene. It may be irregular: a torn pixel edge, organic mass, stepped fragment, narrow band, path-like form, or asymmetrical cluster. It need not be a rectangle or a hard mask, and source-born paths or contours may extend slightly beyond it when they strengthen the composition. The extension must remain sparse and must not create a second scene.

Target proportions for soft-edged paper mode:

- both modes: cluster normally `8%-18%` of the full canvas, `25%` absolute maximum only when explicitly justified, and paper/blank field `70%-90%`;
- a slender horizon, road, bridge, or crowd may spread horizontally within the cluster, but its total ink area must still respect the global target;
- never enlarge the cluster to fill a photo-shaped rectangle, even when the upload is full-frame.

Do not preserve a complete landscape or street scene inside the small cluster. A source containing sky, horizon, terrain, water, road, buildings, vegetation, vehicles, or people must be reduced to one dominant relationship plus at most one supporting cue. Never keep foreground, middle ground, and background as three readable layers; never retain both sides of a scene merely to make a self-contained miniature. The cluster's meaningful bounding box should normally stay within `65%` of canvas width and `40%` of canvas height. A source-born slender path or band may reach `75%` width only when its height remains below `18%` and its marks are sparse. These bounds describe the whole cluster, not each object separately.

These area and bounding-box limits apply only to soft-edged paper mode. In full-bleed source mode, the canvas may be `100%` occupied, but the reconstruction must still use no more than four broad value planes and one to three source relationships. Do not turn full bleed into a detailed miniature, a uniform pixel filter, or a hard rectangular panel.

Place the territory deliberately rather than centering it by habit. Apply this priority order:

1. Honor an explicit user placement: center, upper-left, upper-right, lower-left, lower-right, or another clearly described region.
2. In `fuse`, when placement is not specified, preserve the uploaded image's subject/cluster location and its useful opening or quiet direction. Map that relative position to the paper field, including an intentionally off-center or corner composition when the source supports it.
3. Otherwise choose the location that balances visual weight from center, upper-middle, lower-middle, or any quadrant. When the source anchor is centered but its direction or negative space supports an offset, move the cluster `10%-20%` of the canvas dimension toward the quieter region. Center is allowed only when it is explicitly requested or clearly necessary to preserve a symmetric/front-facing source relationship, not as a universal fallback.

For all placements, keep the outermost meaningful pixel at least `6%` of the corresponding canvas dimension from every edge. Corner placements must retain breathing room on both adjacent edges; never let a mark touch or clip the boundary. Do not fill the canvas first and then try to erase a margin.

## Create Mode

### 1. Interpret The Brief

Extract subject, defining gesture or silhouette, spatial relationship, mood, palette direction, aspect ratio, pixel scale, and any explicitly approved text. If the brief describes a scene, select one visual event or relationship rather than rendering all scenery.

### 2. Distill And Compose

Reduce the idea to one primary mass, axis, rhythm, or color relationship plus at most two supporting marks. Define the irregular territory and blank field first. Keep the cluster normally within `8%-18%` of the portrait canvas so the paper dominates at thumbnail size; use the `25%` hard maximum only for an explicitly requested larger subject.

Resolve the field color and placement before rendering. Follow the adaptive field-color and territory-placement priority rules above; a user-specified location or color takes precedence, while an unspecified `create` composition should vary its position when the brief's visual weight allows it rather than defaulting to a dead-center cluster.

### 3. Render And Inspect

Generate one finished abstract pixel editorial artwork. Verify that it is not a complete scene, generic icon, uniform pixel texture, or cluttered collage; that the pixel blocks are coarse and crisp; and that the blank field is genuinely empty. Regenerate once if any of these fail.

Add a title only when the user asks for an editorial title or supplies text. Otherwise output no typography, labels, captions, signatures, logos, or watermarks.

## Fuse Mode

`fuse` is an editorial reinterpretation, not a local photo filter. The default result is one complete abstract pixel composition on a paper field. The upload is the sole analysis source; it is not automatically preserved as a large photographic area.

### 1. Read The Photo

Write an internal source dossier:

- **Anchor:** the subject or relationship that must remain recognizable;
- **Masses:** the largest one to three visual shapes;
- **Axes:** paths, horizons, rooflines, wires, gestures, or diagonals;
- **Rhythm:** repetition, intervals, density, overlap, and asymmetry;
- **Color roles:** dominant, structural, neutral, and accent colors;
- **Negative space:** an opening or quiet direction worth preserving;
- **Mood:** the feeling to retain after detail is removed.

The photograph is the sole content source. Do not introduce another image, scene, object, symbol, or unsupported color.

### 2. Classify Subject Salience

Decide whether the upload has a **clear dominant subject** before choosing marks:

- **Clear subject:** one object, person, building, vehicle, animal, or tightly grouped form has a dominant silhouette, scale, contrast, or color. Allocate nearly all of the normally `8%-18%` cluster to that anchor. Keep one to three identity cues and omit the rest of the scene; secondary content becomes at most one quiet axis, shadow, or color field.
- **No clear subject:** no single form dominates. Do not invent a focal object. Distill only the strongest spatial gesture, horizon, rhythm, density, or color relationship into a smaller, quieter cluster, normally `8%-15%` of the canvas.

This classification is mandatory. Never give equal pixel detail to every object.

### 3. Reconstruct The Abstract Pixel Cluster

Select soft-edged paper mode or full-bleed source mode before drawing. For continuous landscape, seascape, or panoramic sources, full bleed may better preserve the source's spatial logic; for an isolated person/object/building, use soft-edged paper mode. Do not create an intermediate hard rectangle.

Place the selected motif directly on the clean paper field, with no photo panel, shadow, frame, card edge, collage effect, or seam decoration. If the user explicitly asks to retain some original pixels or photographic evidence, keep only a small irregular fragment inside the same normally `8%-18%` cluster; it must never become a second large region. Preserve only the source's selected relationships:

- one to three minimum identity cues;
- major mass and relative scale;
- one or two axes or gestures;
- rhythm, intervals, overlap, and asymmetry;
- compact source-aware color roles.

Translate them into coarse pixel masses, stepped bands, broken silhouettes, or segmented paths. Use low-frequency block blur: merge nearby values, lose portions of the contour, and let a few blocks dissolve into the paper. Keep the cluster gathered and intentional. Let the abstraction suggest the photo rather than reproduce it. Do not make a complete miniature scene, a literal thumbnail, or an abstract painting unrelated to the upload.

Before drawing in soft-edged paper mode, anchor the cluster to the source's relative location when the user has not specified one. Preserve a corner or edge-biased placement when that location is part of the source's composition, but inset the result so no meaningful mark touches the canvas boundary. Do not recenter solely because the paper field is portrait. In full-bleed source mode, remove the inset requirement and let broad source-derived planes continue through every edge.

### 4. Text And Finish

Render one short English title only when the user requests editorial typography or when the instruction explicitly asks for a titled poster. Keep it on the clean paper field, restrained and secondary to the image. Never add title options, explanatory copy, dates, location labels, palette swatches, UI, logos, signatures, or watermarks by default.

Inspect the final work at full size and thumbnail size. Correct only the failed variable: source fidelity, abstraction, cluster territory, pixel scale, palette, balance, or blank-space cleanliness.

Before returning, perform a layout audit: name the actual field-color family/value; estimate the cluster's quadrant, width, height, area share, and nearest edge inset; and count readable scene layers. Revise when the field has a visible halo or vignette, the placement lacks a stated reason, more than two scene layers remain, or the numeric limits above are visibly missed.

## Prompt Requirements

For `create`, state:

1. the abstract subject and defining relationship;
2. the selected boundary mode (soft-edged paper or full-bleed) and why it fits the brief/source;
3. the territory shape and placement, including whether it follows an explicit location, source-relative location, or visual-weight decision;
4. the chosen paper-field color and whether it comes from an explicit user choice or brief/mood fit;
5. the portrait `3:5` canvas, normally `8%-18%` cluster (`25%` hard maximum only when explicitly justified), and `70%-90%` paper target when using paper mode;
6. the primary mark family and coarse block size;
7. the compact palette and explicit textlessness unless text is requested;
8. exclusions against full scenes, filters, hard rectangular crops, and decorative clutter.

For `fuse`, state:

1. `one sparse abstract pixel composition on a portrait 3:5 paper field` or `one intentional edge-to-edge full-bleed pixel composition`;
2. the selected boundary mode and why it fits the source;
3. whether the source has a clear dominant subject or no clear subject;
4. the anchor, masses, axes, rhythm, negative space, and color roles retained;
5. the adapted paper-field color and actual placement/quadrant when using paper mode, with a `6%` minimum edge inset;
6. the normally `8%-18%` cluster (`25%` hard maximum only when explicitly justified) / `70%-90%` paper target when using paper mode, or the full-bleed plane/edge coverage when using full-bleed mode;
7. the specific cues distilled into large low-frequency pixel blocks with selectively lost contours;
8. `no large photographic panel, no hard pasted rectangle, no uniform full-frame photo filter, no split-screen comparison, no duplicated image, no invented objects, and no unrequested text`.

Do not use prompts that only say `make it pixel style` or `apply a soft pixel filter`.

## Quality Gate

Reject or revise when any applicable condition fails:

- The upload has been turned into a full-frame pixel filter or a complete redraw.
- The canvas is not portrait `3:5` without an explicit user-requested ratio.
- Less than `70%` of the canvas reads as clean paper/blank space, the main cluster exceeds the normal `18%` target without explicit justification, or it ever exceeds the `25%` hard maximum.
- A clear dominant subject is not given priority, or secondary objects receive comparable detail.
- A source with no clear subject is forced into an invented focal object instead of a quiet relationship study.
- The abstract cluster becomes a complete scene, literal thumbnail, generic icon, or unrelated painting; reject especially when foreground, middle ground, and background all remain readable.
- The subject's identity cannot be evoked through its remaining mass, axis, rhythm, or color relationship.
- The territory was not intentionally chosen before rendering or expands into a second scene.
- The selected boundary mode is unjustified, or a full-bleed source was reduced to a floating rectangle despite its continuous spatial composition.
- Soft-edged paper mode has a clean rectangular perimeter, uniform sticker-like outline, straight shared baseline, or visible pasted-panel seam; repair the perimeter with source-derived irregular erosion and value-matched dissolving marks.
- Full-bleed source mode leaves an unintended paper margin, inset panel, border, or abrupt rectangular crop, or it behaves like a uniform full-frame pixel filter instead of a simplified plane-based reconstruction.
- The paper-field color ignores an explicit user color, lacks sufficient contrast with the anchor, or was selected as a mechanical rotation of the default swatches.
- The cluster is mechanically centered, fails to follow an explicit or source-relative placement, or any meaningful mark touches/clips an edge (less than `6%` inset on the nearest corresponding dimension).
- The cluster's meaningful bounding box exceeds `65%` width or `40%` height without the narrow-band exception, or a landscape/street upload retains multiple competing subjects instead of one dominant relationship.
- The paper field contains scenery, objects, particles, texture, shadows, borders, swatches, or unrequested text.
- Pixel blocks are too small, overly detailed, sharply traced, anti-aliased, or inconsistent with the low-frequency coarse grid.
- A large retained photo area, clean straight split, before/after comparison, or pasted-on sticker effect appears.
- Unsupported colors, decorative symmetry, dense regular grids, or unrelated new elements compete with the source.
- Unrequested titles, labels, captions, dates, logos, watermarks, or UI appear.

Correct only the failed variables and inspect again.

## Return The Result

Return the generated or edited image and the final prompt used. Add a compact production note:

- **Command:** `create` or `fuse`;
- **Source read:** the anchor and relationships retained;
- **Abstraction:** the pixel masses, axes, rhythm, and mark families used;
- **Composition:** `3:5` canvas, boundary mode and why it fits, chosen paper-field color (paper mode), cluster placement and basis or full-bleed edge coverage, edge inset when applicable, cluster share, pixel scale, and paper/blank-field share when applicable;
- **Check:** what was visually verified and any remaining limitation.

Do not claim that an image was generated, edited, or inspected unless that action actually occurred.
