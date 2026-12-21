# Step 5 — Generate continuation segments (multi-segment)

## Segment duration defaults
- The **first segment defaults to 5 seconds** — unless the user **strictly requires** a different length, do not generate a different first-segment length on your own.
- Each **continuation segment defaults to 10 seconds** when the user has no explicit requirement.
- Only deviate from these defaults when the user **explicitly** asks for a specific duration.

## Generating each continuation

For segment 2 and later (after the user chooses "generate next segment" in step 7):

- **Must reference the choreography and the character image before generating every segment**: each ref2v call **must** include the dancer reference image(s) in `input_urls` AND that segment's **`CHOREOGRAPHY` line** in the prompt — never generate a segment without both. This segment's continuation choreography is the **sole action reference**; the character image is the **strict visual reference**.
- **do NOT pass the previous segment video** — `video_urls` stays empty for every segment (normal mode). Passing a reference video makes ref2v imitate its dance moves (the "new segment is basically identical to the reference" problem), which overrides the continuation choreography. Continuity is carried by still references + the previous choreography document:
  1. the **dancer reference image(s)** (character + outfit, strict rule; **must be displayed on the canvas, `add_to_canvas=true`**);
  2. the **continuation choreography** (the `CHOREOGRAPHY` line, written from the previous segment's choreography document) as the **sole action reference**;
  3. the tempo-lock prompt keeping style/tempo consistent, **including the `AUDIO:` line** (tempo-matched music; no percussion / accent-strike SFX).

- Prepend the **CONTINUATION prefix** (below); default duration **10 seconds**.

- **Choreograph before EVERY segment (mandatory, except Video-reference mode)**: before generating any segment — including each continuation — **must first choreograph that segment's dance**. For continuations, follow **Continue from the previous choreography document** below, then put that timeline in the prompt's `CHOREOGRAPHY` line. **If the user provided a detailed script (剧本), do not choreograph and do not add style/tempo/texture constraints — use the script verbatim for the time range this segment covers (see step 2.2).**

- **Same dancer in every segment (strict, with slight optimization allowed)**: the dancer must be **clearly the same character** in every segment and the final video — same identity, facial features and recognizable appearance, with a consistent (slightly optimized) body proportion and the same outfit (unless the user explicitly requests an outfit change). **Real-person characters**: the full body must stay complete (not cropped) and the legs are visually lengthened **only** via the consistent slight low-angle up-shot (about 10–20°). For other art styles the character is **strictly unchanged**.
- **Same camera in every segment**: keep the **same slight low-angle up-shot (about 10–20°)** and the **chosen framing (full-body or half-body)** in every segment; do not use an extreme low angle that compresses the head/upper body.

- Segment naming: segment n uses `dance_segment_{n}`, entity_type: `dance_segments`.

## Continue from the previous choreography document (mandatory)

Dance continuity comes from the **previous segment's choreography document**, not from inventing a disconnected new combo.

Before generating segment n (n ≥ 2):

1. **Read** the canvas document `dance_choreography` from the previous segment. Identify its **last phrase**: primary engine, ending pose, weight/standing leg, arm/head follow-through, `SPEED:` / `FLOW:`, and leftover momentum.
2. **Write the next phrases** of that same dance for this segment's duration (default 10s), using the **same** locked style pack section / BPM / texture. This is **step 2.2 applied to the next section of the piece**.
3. **Opening phrase must connect**: the first phrase of this segment starts from the previous last phrase's ending state (same pose/weight/momentum, or an explicit transition out of it). Adjacent phrases — including across the segment cut — must share a connecting body part or kinetic chain; do not teleport into a new pose; do not reset to a neutral stance.
4. **Advance the choreography**: write the **next** moves, not a repeat of the previous segment's phrase list. Same style vocabulary is required; copying the previous timeline verbatim is not.
5. **Save/update** `dance_choreography` on the canvas. Start the document with a `CONTINUES FROM` line that names the previous last phrase / ending state, then the new phrase-level timeline (timestamps restart at 0s for this clip). Copy that timeline into this segment's `CHOREOGRAPHY` line, including `SPEED:` and `FLOW:` on every move.

Example `CONTINUES FROM` + opening:

```
CONTINUES FROM: previous last phrase = hip rock L-R as engine, weight on right, right arm chest-high, SPEED: continuous moderate, FLOW: weight-transfer
- 0–2s: Primary engine = same hip rock carrying into a step-touch onto the left, starting from weight on right (do not reset stance), SPEED: continuous moderate ~1 cycle/beat, FLOW: weight-transfer; right arm follows the hip, SPEED: moderate, FLOW: carry-through.
```

## CONTINUATION prefix (segment 2 and later)
Prepend to the prompt:
`CONTINUATION: this segment continues the same dancer, same stage/scene, same lighting, same camera position and the same dance style and tempo as the previous segment. The dance itself continues from the previous choreography document: start from that segment's ending pose, weight and momentum, then perform the NEXT phrases in the CHOREOGRAPHY line. Do not reset to a neutral pose; do not restart a disconnected combo. The previous segment video is NOT the motion reference — follow this segment's CHOREOGRAPHY line only. Keep the same AUDIO rule: music matching the dance tempo/groove; no percussion, kick, snare, clap, or accent-strike SFX.`
and keep the MOVES line in the same dance style, using move names from the **same** locked section of `references/styles/style-one.md` / `style-two.md` / `style-three.md`, chosen as the **next** phrases after the previous document (not a copy of its exact timeline).

## Video-reference mode (user uploaded a dance video)
- The **uploaded dance video** is the motion reference for EVERY segment — pass `video_urls=[uploaded dance video]` for segment 1 and every continuation; **do NOT prepend the CONTINUATION prefix** (the "next phrases / do not reset" wording does not apply); keep describing the character performing the uploaded dance moves; still include the `AUDIO:` line (tempo-matched music, no percussion / accent-strike SFX). If the user instead wants NEW continuation moves (not copying the uploaded clip), fall back to the continue-from-choreography-document still-reference flow above.

**No background image is generated separately for any segment** — the background is produced naturally by the video generation.
