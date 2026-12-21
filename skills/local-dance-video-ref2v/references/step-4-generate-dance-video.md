# Step 4 — Generate the first segment with ref2v

Call the video generation tool with the **ref2v** channel (reference-to-video) to generate the first dance segment:

- `gen_mode=reference_to_video`, orientation **portrait** (9:16).
- `input_urls` = the **dancer reference image(s)** from step 3 (combined with the choreography in the prompt).
- `video_urls`: **empty** in normal mode (do not pass the previous segment video — see step 5); in **Video-reference mode** pass `video_urls=[the uploaded dance video]` so the moves follow it.
- Prompt: fill the **tempo-lock prompt template** below with the user choices (priority) or the step 2 analysis values, and append the **`CHOREOGRAPHY` line** from step 2.2 as the **sole action reference**. The `CHOREOGRAPHY` line MUST be the phrase-level timeline from step 2.2: time + **primary engine** + follow-through + `SPEED:` + `FLOW:` (e.g. `CHOREOGRAPHY: 0-3s: hip-led turn to camera, SPEED: moderate 0.8s, FLOW: ease-in; arms follow, SPEED: moderate, FLOW: carry-through; 3-7s: hip rock L-R as engine, SPEED: continuous moderate ~1 cycle/beat, FLOW: weight-transfer; right arm follows hip, SPEED: moderate, FLOW: carry-through; one hip pop accent, SPEED: snap 0.3s, FLOW: rebound`). Never a prose summary; never drop `SPEED:` / `FLOW:`; **do not** expand it into unrelated 0.5s snaps per limb. **If the user provided a detailed script (剧本), the `CHOREOGRAPHY` line is that script verbatim — do not rewrite, re-time, or re-quantify it; copy it unchanged, and do NOT add any style/tempo/fluency constraints on top of it (no dance-style label, no BPM/tempo tier, no movement-texture wording) — the script alone defines the action; keep only the character/outfit/camera/scene lines and the `AUDIO:` line.**
- Duration: first segment defaults to **5 seconds** (deviate only if the user strictly requires a different length).
- **AUDIO (mandatory on every `generate_video` call, including Video-reference and detailed-script):** keep in-clip music that **matches the dance tempo/groove**. `BPM` / `snap` / `accent` / `hit` describe **body timing only**, not drums. Always include the `AUDIO:` line from the template. Never omit it.

## Tempo-Lock Prompt Template

The core of this skill. Fill placeholders with user choices (priority) or the step 2 analysis values. Pick the **DANCE PACE LOCK** block that matches the locked **movement texture**. Do not use `high-energy`, `BOLD and relentless`, or `every beat triggers a clear, sharp weight shift`.

**Video-reference mode (user uploaded a dance video):** do NOT use this template's MOVES/CHOREOGRAPHY wording as the action reference — the uploaded video is the motion reference. Instead, in the prompt describe the character performing the uploaded dance moves (e.g. "the character performs the exact dance moves from the uploaded reference video, same style, same tempo, same energy, same moves as the reference, with natural human continuity"), keep the character/outfit/camera/scene lines **and the `AUDIO:` line**, and **do NOT add any "do not copy the video" wording** in this mode.

### Fluid / flowing texture

```
{dance style} dance, {tempo tier} tempo about {BPM} BPM, match BPM without chopping the phrase.
DANCE PACE LOCK: keep exactly the reference clip's speed with continuous phrasing,
ease-in/out, kinetic chain (weight shift through hips into torso and arms),
overlapping follow-through; no robotic holds, no pose-to-pose snapping,
no slow-motion, no dead frozen pauses.
MOVES: {signature moves, itemized with body parts, range, SPEED: and FLOW: per item;
mark one primary engine and the rest as follow-through}
CHOREOGRAPHY: {phrase-level timeline from step 2.2 — time + primary engine + follow-through
+ SPEED: + FLOW:; do not omit tags; do not explode into 0.5s independent limb snaps}
ARTICULATION: fluid/flowing body articulation, lively confident facial
expression, {eye contact / interaction with camera}.
CAMERA: {full-body shot — the dancer's full body occupies about 3/4 of the vertical frame height; or half-body shot — waist-up/chest-up, upper body about 3/4 of the frame height, per the user's choice; static or slight push-in} showcasing the dancer's body and movement.
SCENE: {lighting/background/props/backup dancers}
AUDIO: music matching the dance tempo and groove (melody / musical bed). BPM, snap, accent, and hit are body timing only, not drums. No percussion, no kick, no snare, no clap, no hi-hat, no drum hits, no accent-strike SFX.
Keep the groove continuous — match the reference clip's tempo without chopping the phrase.
```

### Sharp / staccato texture

```
{dance style} dance, {tempo tier} tempo about {BPM} BPM, match BPM without chopping the phrase.
DANCE PACE LOCK: keep exactly the reference clip's speed; accent hits use plie/prep
and rebound; between hits the body keeps a micro-groove; never freeze-frame
between poses; no slow-motion.
MOVES: {signature moves, itemized with body parts, range, SPEED: and FLOW: per item;
snaps must be FLOW: rebound or ease-in}
CHOREOGRAPHY: {phrase-level timeline from step 2.2 — time + primary engine + follow-through
+ SPEED: + FLOW:; do not omit tags; do not explode into 0.5s independent limb snaps}
ARTICULATION: sharp/staccato accents on a living groove, lively confident facial
expression, {eye contact / interaction with camera}.
CAMERA: {full-body shot — the dancer's full body occupies about 3/4 of the vertical frame height; or half-body shot — waist-up/chest-up, upper body about 3/4 of the frame height, per the user's choice; static or slight push-in} showcasing the dancer's body and movement.
SCENE: {lighting/background/props/backup dancers}
AUDIO: music matching the dance tempo and groove (melody / musical bed). BPM, snap, accent, and hit are body timing only, not drums. No percussion, no kick, no snare, no clap, no hi-hat, no drum hits, no accent-strike SFX.
Match the reference clip's tempo; body hits rebound instead of locking into a still pose.
```

**Detailed script (剧本) provided:** do NOT use the template's style/tempo/texture wording as constraints — the script is the sole action reference; keep only the character/outfit/camera/scene lines, the `AUDIO:` line, and the verbatim `CHOREOGRAPHY` line.

**No reference video:** when the user did not provide a reference video, there is no reference clip — replace the reference-based wording with the **user-selected tempo tier/BPM**: in DANCE PACE LOCK write `keep exactly {user-selected BPM} BPM, match BPM without chopping the phrase` (omit "reference clip's speed"), and close with `match the user-selected {tempo tier} tempo without chopping the phrase`.

Fill the SCENE line with the user-provided background or the explicitly stated background style; if none, default to a simple stage that fits the character type (realistic vs anime) — the background is **not** tied to the dance style. Keep the same background across segments. A user-provided background or an explicitly stated background style always wins. **No background image is generated separately** — the background is produced naturally by the video generation.

Use the **chosen framing** — full-body (dancer's full body about 3/4 of the portrait frame height) or half-body (waist-up/chest-up) — per the user's choice (or the style-file recommendation the user accepted), unless the user explicitly asked for a different shot size.

## MOVES line and guard phrase (from the selected style pack section)

If a reference video exists and the user wants the moves to resemble it more closely, transcribe the MOVES line item-by-item from the signature moves recognized in step 2, each with `SPEED:` and `FLOW:` tags, one primary engine plus follow-through. Without a reference video, **itemize MOVES from the locked section** of `style-one.md` / `style-two.md` / `style-three.md` (move names, body parts, range, prompt tips, `SPEED:` and `FLOW:`). Other (custom): itemize from the user's description only, still with `SPEED:` and `FLOW:` on every item.

When the user provided a detailed script, the MOVES/CHOREOGRAPHY content follows the script — do not replace it.

**Transition timing:** follow the **Timing** of the locked style section (setup + execution + exit, explicit transitions, no high-momentum hard cuts). Fit all moves into the segment length.

**Guard phrase:** unless a detailed script is provided, always append: `natural weight transfer and follow-through, ease in and out of each move, no robotic pose-to-pose, no limb overlap or distortion`. Do not use `clean pose-to-pose` as the guard (it reads as robotic keyframes). Extra prompt tips from the locked style section may still be added after this guard. When copying wording such as `on snare/kick` or `accent hit`, treat it as **body timing**, never as a request for drum/percussion audio.
