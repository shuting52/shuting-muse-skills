---
name: dance-video-ref2v
display_name: dance-video-ref2v
description: Use when the user wants to create a short dance video whose dance style, tempo/speed and fluency match an uploaded or linked reference dance video, by first preparing dancer reference image(s) and then always generating the video with ref2v (reference-to-video); also use when the user asks to animate a dancer at the same pace as a reference clip, or wants a new dancer performing in the same dance style and speed as a reference video, or when the user wants a dance video without a reference video
---


# Dance Video (Ref2V) — reference-tempo dance video

Create a short vertical dance video whose style / tempo / speed / fluency follow an uploaded or linked reference dance video (or the user's choices when there is no reference), always generated with **ref2v**. When the user uploads a dance video, use it directly as the dance-motion reference and replicate its moves (**Video-reference mode**); a character image the user uploads is the strict character reference.

## Reference files — read on demand

**Do not read every file up front.** Read the current step file, then (after a style is locked) **exactly one** style pack from the table below. Use only the locked style’s section inside that pack. Other (custom) uses no style file.

### Workflow steps

- `references/step-1-collect-inputs.md` — Step 1: collect inputs (reference video / character image / length), asset naming.
- `references/step-2-analyze-and-lock-parameters.md` — Step 2: analyze reference; lock style (category, then street sub-style if needed) → tempo → texture; then read one style pack.
- `references/step-2-2-choreograph.md` — Step 2.2: choreograph using the locked style pack section; one primary engine per phrase; every move must include `SPEED:` and `FLOW:` (Fluid defaults to continuous/moderate).
- `references/step-3-prepare-character.md` — Step 3: prepare the dancer reference image(s).
- `references/step-4-generate-dance-video.md` — Step 4: generate the first segment with ref2v; tempo-lock splits Fluid vs Sharp (kinetic chain / prep+rebound, not every-beat hard cuts).
- `references/step-5-generate-segments.md` — Step 5: generate continuation segments (multi-segment + CONTINUATION prefix); next-segment choreography continues from the previous segment's choreography document.
- `references/step-6-verify-and-retry.md` — Step 6: verify and retry (+ retry phrases).
- `references/step-7-between-segment-decision.md` — Step 7: between-segment decision.
- `references/step-8-final-composition.md` — Step 8: final composition with `mix_clips`.
- `references/notes.md` — honest notes, honest feedback, tool notes.

### Dance styles — read one pack after Step 2

| Pack | File | When to read (use only the locked section) |
|---|---|---|
| style-one | `references/styles/style-one.md` | Any **Street** sub-style: Hip-hop, Popping, Locking, Breaking, House, Krump, Waacking, Vogue, Shuffle |
| style-two | `references/styles/style-two.md` | **K-pop**, **Urban**, **Hand-gesture**, or **Jazz** |
| style-three | `references/styles/style-three.md` | **Contemporary**, **Dancehall**, **Latin**, or **Folk** |
| Other (custom) | — | User's own description; do not read a style file |

## Hard constraints
- **No real-person likeness**: never reproduce the likeness of any real person (actor, celebrity, or the user) as the dancer. Treat the dancer as a fictional character.
- **No copyrighted characters / IP / music**: do not replicate a specific copyrighted character, franchise, or the exact copyrighted lyrics/track of a real song.
- **Strict character rule**: once a dancer reference image is set, keep the same character (identity, face, outfit) in every segment and the final video; do not change the outfit unless the user explicitly asks.
- **Detailed script (剧本) rule**: if the user provides a detailed script, it is the **sole action reference** — do not ask the user to select dance style / tempo / movement texture, and do not add any style/tempo/fluency constraints on top of the script; follow it verbatim.

## Tool settings
- **Generation**: always use the ref2v video channel for the dance video; `gen_mode=reference_to_video`; portrait (9:16) orientation. In-clip music should match the dance tempo/groove; **never** generate percussion / kick / snare / clap / accent-strike SFX (`AUDIO:` line on every `generate_video` call).
- **Character image** (when needed): `generate_image` with a portrait-oriented full-body/half-body output. **Hard-code the image channel — never omit `model`**: text-to-image **must** use `model='t2i.hd.lite'` (no reference image); image-to-image **must** use `model='i2i.hd.lite'` plus `input_urls` (has a reference image). Do not use bare `t2i` / `i2i` or `.hd` without `.lite`.
- **Asset saving**: display the reference video and character image(s) on the canvas.

## Workflow overview
Follow the per-step files in order (each step is self-contained). After Step 2 locks a style, read **only** the matching style pack from the table above and use that style’s section.

1. **Step 1** — collect the reference dance video (optional) and character image (optional); note the requested length. Detect Video-reference mode.
2. **Step 2** — if a reference video exists, analyze it; otherwise skip. Lock the **3 key parameters**: dance style (category, then street sub-style if Street) → tempo tier+BPM → movement texture, via one-at-a-time `set_guidance` button rounds (**at most 5 buttons per call**; 5th is `Other` to page the rest); user choices take priority. Then read one style pack. **If the user provided a detailed script (剧本), skip the 3-parameter selection entirely — do not ask for style/tempo/texture; the script is the sole action reference and must be followed verbatim.**
3. **Step 2.2** — choreograph the dance from the locked style pack section (or the verbatim script) and save it to the canvas; self-written scripts must tag every move with `SPEED:` and `FLOW:`, one primary engine per phrase (not a stack of snaps).
4. **Step 3** — prepare the dancer reference image(s) (uploaded character = strict reference; otherwise generate one).
5. **Step 4** — generate the first segment with ref2v using the texture-split tempo-lock prompt + `CHOREOGRAPHY` line; Fluid = kinetic chain / ease-in-out; Sharp = prep + rebound, not freeze-frame cuts.
6. **Step 5** — for each requested continuation, generate a new segment whose moves **continue from the previous segment's choreography document** (same style/character/scene/tempo; dance continuity — do not start a disconnected new combo).
7. **Step 6** — verify each result with `recognize_video`; retry up to 2 times if needed.
8. **Step 7** — after each segment, offer "generate next segment / finish" via `set_guidance`.
9. **Step 8** — when the user chooses to finish, compose the final video with `mix_clips` (concatenate segments; keep in-clip music, **no** `generate_music`).

## Output summary
Deliver the final composed video (concatenated segments) as `final_dance_video` (entity_type `final_videos`). If only one segment was requested, that segment is the deliverable.