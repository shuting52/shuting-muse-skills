# Step 2 — Analyze and lock parameters

If the user provided a reference dance video, call `recognize_video` on it and extract/record these fields as default suggested values. If the user did **not** provide a reference video, there is no dance reference — skip the video analysis; the three key parameters come from the user's button choices below and the remaining spec items come from the user's description or defaults (character type, default full-body camera, default simple stage).

## Detailed script (剧本) provided — skip the 3 key parameter selection

If the user provided a **detailed script (剧本)** in step 1 (with timing, beats, moves, body parts, etc.), **do NOT run the button rounds below** — do not ask the user to select dance style, tempo tier/BPM, or movement texture, and do not add any style/tempo/fluency constraints. The script is the **sole action reference**: save it verbatim (step 2.2) and use it directly as the `CHOREOGRAPHY` line (step 4). The rest of this file applies only when no detailed script was provided.

- **Dance style** (category + street sub-style when needed; see buttons below)
- **Tempo tier + estimated BPM**: <80 slow; 80-110 medium; 110-135 fast; >135 very fast. Also estimate movement density per beat (e.g., "about 2 clear moves per second").
- **Energy level and movement texture**: sharp/staccato or fluid/flowing.
- **Signature moves list** — after the style is locked, take names from the **one** matching section in the style pack (do not invent a parallel vocabulary).
- **Dancer appearance and outfit** — **strict character rule**: if the user uploaded a character image, the dancer's appearance/outfit **must be exactly that uploaded character's**, regardless of what the reference video's dancer looks like; never record/generate a different person. **Unless the user explicitly requests a change, never change the uploaded character's outfit** (fabric, colors, style, accessories) in any segment or in the final video. If no character was uploaded, describe the look from the user's description or the reference video's dancer (used to generate/align the character reference image).
- **Camera and scene**: shot size (**default full-body**: the dancer's full body occupies about 3/4 of the vertical/portrait frame height; **half-body option**: waist-up/chest-up, upper body about 3/4 of the frame height — the user chooses full-body vs half-body when preparing the character image; the selected style file may recommend half-body, e.g. hand-gesture dance), camera movement (static/push-in/tracking), lighting mood, background, presence of backup dancers.

## The three key parameters the user MUST select via buttons

After the analysis (or, with no reference video, right away), **must** call `set_guidance` to provide button options (`set_guidance` is an always-available tool; it does not need to be listed in allowed-tools). Progress **one round at a time**. Do not dump every style pack into context.

**Button page size (hard):** every `set_guidance` call shows **at most 5** buttons. If a round has more than 5 choices, show the first **4** real options plus **`Other`** as the 5th. Clicking `Other` is **not** a style lock — immediately call `set_guidance` again with the next page (again 4 + `Other`, or all remaining if 5 or fewer). `Other` is only a pager. `Style: Other (custom)` is a real choice (custom dance) and must only appear on the last category page; never use it as the pager.

**The user's choices take priority over the automatic analysis.** All later steps (choreography, prompt, verify/retry) follow those choices. **This section does NOT apply when the user provided a detailed script (剧本).**

### Round 1 — category (first)

Full list (in order; paginate — do not dump all at once):

1. `Style: Street dance`
2. `Style: K-pop choreography`
3. `Style: Urban`
4. `Style: Hand-gesture dance`
5. `Style: Jazz`
6. `Style: Contemporary`
7. `Style: Dancehall`
8. `Style: Latin`
9. `Style: Folk`
10. `Style: Other (custom)`

**Page 1 (show these 5):** `Style: Street dance` / `Style: K-pop choreography` / `Style: Urban` / `Style: Hand-gesture dance` / `Other`

**If the user clicks `Other` → Page 2:** `Style: Jazz` / `Style: Contemporary` / `Style: Dancehall` / `Style: Latin` / `Other`

**If the user clicks `Other` again → Page 3:** `Style: Folk` / `Style: Other (custom)`

The user may also reply in text; follow their text.

### Round 1b — street sub-style (only if Round 1 was Street dance)

Full list (in order; paginate):

1. `Street: Hip-hop`
2. `Street: Popping`
3. `Street: Locking`
4. `Street: Breaking`
5. `Street: House`
6. `Street: Krump`
7. `Street: Waacking`
8. `Street: Vogue`
9. `Street: Shuffle`

**Page 1 (show these 5):** `Street: Hip-hop` / `Street: Popping` / `Street: Locking` / `Street: Breaking` / `Other`

**If the user clicks `Other` → Page 2:** `Street: House` / `Street: Krump` / `Street: Waacking` / `Street: Vogue` / `Other`

**If the user clicks `Other` again → Page 3:** `Street: Shuffle`

If Round 1 was **not** Street, skip Round 1b.

### After the style is locked — read one pack only

Call `read_skill_file` on **exactly one** pack path. Use **only** the locked style’s `##` section inside that pack. Do not read the other packs. Do not mix sections.

| Selection | File | Section |
|---|---|---|
| Any Street sub-style (Hip-hop / Popping / Locking / Breaking / House / Krump / Waacking / Vogue / Shuffle) | `references/styles/style-one.md` | matching `##` heading |
| K-pop / Urban / Hand-gesture / Jazz | `references/styles/style-two.md` | matching `##` heading |
| Contemporary / Dancehall / Latin / Folk | `references/styles/style-three.md` | matching `##` heading |
| Other (custom) | none — choreograph from the user's words only | — |

If the reference video clearly matches a sub-style, **suggest** that sub-style in your text, but the user's button (or text) still wins.

### Round 2 — tempo (only after style is locked)

Buttons: `Tempo: Slow <80 BPM` / `Tempo: Medium 80-110 BPM` / `Tempo: Fast 110-135 BPM` / `Tempo: Very Fast >135 BPM`

### Round 3 — movement texture (only after tempo)

Buttons: `Texture: Sharp/Staccato` / `Texture: Fluid/Flowing`

After each round, write the value into the spec: {user-selected style}, {user-selected tier+BPM}, {user-selected texture}. Once the three key parameters are set, confirm the remaining spec items (appearance/outfit/camera/scene) in 2-3 sentences of text:

- **Appearance/outfit**: always the uploaded character's look when the user uploaded one (strict character rule — **do not change the outfit unless the user explicitly requests it**); otherwise the user's description, or the reference video's dancer look (when one exists); if the user doesn't care and no character was uploaded, replicate the reference video's look.
- **Camera**: default full-body shot with the dancer's full body occupying about 3/4 of the vertical (portrait) frame height (or the user's chosen half-body framing — waist-up/chest-up, upper body about 3/4 of the frame height; honor a style-file recommendation such as half-body for hand-gesture dance unless the user overrides); keep it unless the user explicitly asks for another shot size.
- **Scene**: user-provided background or explicitly stated background style wins; otherwise default simple stage.

## Background is NOT tied to the dance style

The stage/background does **not** have to match the user-selected dance style. Default is a simple stage that fits the character type (realistic stage for real-person characters, anime-style stage for anime characters). A user-provided background image or an explicitly stated background style always wins. **No background image is generated separately** — the background is produced naturally by the video generation. Mention the chosen background in the scene confirmation text.
