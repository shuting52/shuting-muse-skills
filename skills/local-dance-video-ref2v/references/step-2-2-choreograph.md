# Step 2.2 — Choreograph the dance

## User-provided detailed script takes priority (do not touch it)

If the user already provided a **detailed script (剧本)** in step 1 — with timing, beats, moves, body parts, etc. — **do not rewrite, modify, summarize, or "improve" it**. Save it **verbatim** as the choreography document via `create_document` (name: `dance_choreography`, entity_type: `dance_choreography`) shown on the canvas, and use it **directly, unchanged** as the **`CHOREOGRAPHY` line** in step 4's tempo-lock template. The user's script is the **sole action reference**; the rest of this file applies only when no detailed script was provided.

**No style/tempo/fluency selection or constraints when a detailed script exists**: do **not** ask the user to select dance style, tempo tier/BPM, or movement texture, and do **not** add any style/tempo/fluency wording (no BPM, no tempo tier, no sharp/fluid texture, no "high-energy" pacing) on top of the script. The script's own timing, beats, and moves are the only action reference — never re-time, re-quantify, or impose extra constraints on it.

## Choreograph the dance (only when no detailed script was provided)

After the user has selected **all three** key parameters (dance style / tempo tier+BPM / movement texture), **choreograph the dance before generating any video**.

**Read the one style pack locked in step 2** (`style-one.md` / `style-two.md` / `style-three.md`; see the table in `references/step-2-analyze-and-lock-parameters.md`). Use **only** that style’s section: move names, timing budgets, texture mapping, and prompt tips. Do not read the other packs. If the user chose Other (custom), skip style files and follow the user's description.

Write a **phrase-level** choreography that matches those three choices. Goal: natural, connected dancing — not a stack of disconnected snaps.

- **Structure**: organize the dance in 8-count (or beat-group) phrases that fit the segment length — for the default 5s first segment / 10s continuation segments, choose 2-6 phrases. Each phrase states the **primary engine** plus how the rest of the body follows. Do **not** fill every 0.5s with a separate unrelated body-part snap.
- **One primary chain per timeslice**: pick **one** main driver (feet / hips / chest / arm). All other parts are **follow-through** of that driver. Never put two independent `snap` actions on the same beat.
- **Kinetic chain**: write how force travels (e.g. weight shift → hip → torso → arm, or arm → torso → hip). Adjacent phrases must share a connecting body part or momentum; do not teleport into a new pose. Across segments, treat the previous document's last phrase as the adjacent phrase.
- **Moves per beat**: derive density from the BPM and the locked style section's time budgets. Prefer fewer readable phrases over packing a move every 0.5s.
- **Per-move SPEED (mandatory)** + **FLOW (mandatory)**: every action **must** carry both tags (so step 4 can copy them into the prompt). Do not write a move without them.
  - `SPEED:` qualitative = `snap` / `fast` / `moderate` / `slow` / `continuous`; plus a quantity (e.g. `~1 cycle/beat`, `0.5s`, `1.5 Hz`).
  - **SPEED defaults (avoid stiffness)**:
    - Texture **Fluid**: default `continuous` or `moderate`. `snap` / `fast` at most **1–2 accents per 8-count**.
    - Texture **Sharp**: snaps are allowed but each snap **must** use `FLOW: rebound` or `FLOW: ease-in` (prep → hit → recover). Do not `hold` into a still frame.
  - `FLOW:` must be exactly one of: `ease-in` / `ease-out` / `carry-through` / `rebound` / `weight-transfer`.
  - Example: `hip rock L-R as the engine, SPEED: continuous moderate ~1 cycle/beat, FLOW: weight-transfer; right arm follows the hip, SPEED: moderate, FLOW: carry-through`.
  - Copy `SPEED:` and `FLOW:` unchanged into step 4's `CHOREOGRAPHY` line.
- **Texture**: follow the locked style section's Sharp vs Fluid mapping. Generic fallback: sharp/staccato → crisp hits **with prep and rebound**; fluid/flowing → continuous wave-like transitions and momentum.
- **Style-typical moves**: only the moves listed in the locked style section. Use those exact names in the choreography and later in the `MOVES` line.
- **Transition budgeting (every style)**: budget every move as **setup + execution + exit** and leave an explicit **transition** between distinct body positions. Never chain two high-momentum or incompatible poses back-to-back without a connector. Make sure the sum of all move+transition times fits the segment length. Per-move seconds live in the style section (especially breaking, popping, kicks, dips, floor work).
- **Output**: save the choreography as a document via `create_document` (name: `dance_choreography`, entity_type: `dance_choreography`) shown on the canvas, then feed it into the ref2v prompt as the **`CHOREOGRAPHY` line** (see step 4's tempo-lock template), combined with the dancer reference image(s).
- **Continuations must also be choreographed first (continue the previous document)**: before generating any next segment, **must first read the previous segment's choreography document** on the canvas (`dance_choreography`) and **write the next step of that same dance** — same style/BPM/texture, same style pack section. The continuation is **not** a disconnected new combo: it picks up from the previous last phrase (ending pose, weight, primary engine, momentum) and choreographs the **next phrases**. Do **not** restart from a neutral pose; do **not** repeat the previous segment's phrase list verbatim. Save/update the choreography document on the canvas (include a `CONTINUES FROM` line naming the previous last phrase), and put this segment's timeline in that segment's `CHOREOGRAPHY` line; this continuation choreography is the **sole action reference** for that segment, combined with the dancer reference image(s) (the previous segment video is **never** passed to ref2v). Re-read the same one style pack if needed; do not switch styles unless the user asks. If the user's detailed script already covers the continuation segment, use that part of the script **verbatim** instead of re-choreographing.

## Example — fully quantified choreography (10s, medium shot)

A complete example of a fully quantified choreography (script-style). When the user provides a script at this level of detail, use it **verbatim** (see "User-provided detailed script takes priority" above). This example shows the expected level for self-written choreography: phrase coverage, **one primary engine**, follow-through, and **`SPEED:` + `FLOW:`** on every clause — not a list of unrelated snaps.

Based on the character in the reference image as the prototype. Do NOT alter any features of the character's appearance.

Action Timeline (vertical 9:16, medium shot, fixed eye-level camera, subject centered):

- 0–3 seconds: Primary engine = a three-quarter turn into camera. The character starts about 70 degrees away, then the **feet and hips** rotate her to face the lens, SPEED: moderate 0.8s, FLOW: ease-in. Head and gaze ride the same turn (not a separate snap), SPEED: moderate, FLOW: carry-through. Hands lightly settle the hem as a follow-through of the rotation, SPEED: slow 0.6s, FLOW: ease-out. Expression warms with the arrival, SPEED: slow, FLOW: ease-in. No extra arm hits in this phrase.
- 3–7 seconds: Primary engine = hip rock left–right (amplitude ~10–20 cm), SPEED: continuous moderate ~1 cycle/beat, FLOW: weight-transfer. Kinetic chain: weight shift → hip → torso. Right arm floats chest-high **following the hip**, SPEED: moderate, FLOW: carry-through. Left arm stays soft and rides the same groove, SPEED: continuous moderate, FLOW: carry-through. One chorus accent only: a small hip pop on the downbeat, SPEED: snap 0.3s, FLOW: rebound, then immediately back into the rock. Eyes stay on camera as follow-through of the body, not a separate cue.
- 7–10 seconds: Primary engine = the same hip rock, slightly smaller and faster, SPEED: continuous moderate ~1.2 cycles/beat, FLOW: weight-transfer. Shoulders and fingers are follow-through of the hip (tiny delay), SPEED: moderate, FLOW: carry-through. Optional second accent: a short head nod with the last downbeat, SPEED: snap 0.25s, FLOW: rebound. Smile brightens on the exit, SPEED: slow, FLOW: ease-out. Do not add competing shoulder drops or finger flicks as independent snaps.

Scene: Minimalist indoor space with light gray matte walls. 4 to 5 black Gothic / Visual-kei posters are pasted on the upper right section of the wall. Soft frontal lighting (ring light / softbox), cool white light with minimal shadows on the face. The character stands approximately 0.5 meters from the background wall and 1.5–2 meters from the camera.

Camera: Medium shot (from top of head to mid-thigh), eye-level shot, fixed camera with no push, pull, tilt or pan. Centered framing, shallow depth of field with focus locked on the face. Cool color palette (black / white / gray). The character dances in place without horizontal movement.
