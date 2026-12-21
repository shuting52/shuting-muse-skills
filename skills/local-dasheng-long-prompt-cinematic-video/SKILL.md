---
name: long_prompt_cinematic_video
description: Make cinematic slow close-up beauty/atmosphere videos with an ultra-detailed long prompt written as a director's storyboard plus physics-continuity spec. Use when the user wants a 电影感/氛围感 slow-motion-feel close-up, hair-and-fabric-in-wind shot, or asks for a 5000字提示词 style high-quality video. For 1:1 viral remakes or dance/outfit-change beat videos, use video_remake_1to1 instead.
---

# Long-Prompt Cinematic Video

Method distilled 2026-12-14 from bobolv @bobolv235824's post
(https://x.com/bobolv235824/status/2131763254410248294), rewritten in
our own words for Aiden's workflow. Core claim: for slow cinematic
close-ups, prompt length is the quality lever — write the prompt as a
director's storyboard plus a physics-continuity specification, not as
a stack of adjectives ("电影感/超写实/头发飘动" alone makes the model
improvise). This is the opposite tier from dance/outfit videos, where
long prompts dilute action weight; never use this for beat-sync work.

## Prompt structure (eight sections, in order)

1. **Total spec**: exact seconds, aspect, resolution, fps (Muse cap
   720p/24fps — never write 30fps or frame counts beyond the cap),
   one shot or shot count, opening frame enters the scene directly
   (no fade-in, no empty establishing shot), overall rhythm in one
   line: slow, restrained, no performance feel, like a candid moment.
2. **Person and costume — lock identity and material**: age, build,
   skin texture, makeup level, brow/eye/lip specifics, hair color and
   texture; same person, same hairstyle throughout. Costume down to
   neckline, straps, fold direction, fabric type and translucency.
   Give the fabric's intrinsic color as a hex value AND state how it
   shifts with sky light, shade, and fold depth, so it never renders
   as one flat plastic color.
3. **Space, light, camera — lock the geometry**: where doorframes,
   rails, background layers sit; background people blurred, never
   stealing focus. Light: source, direction, color temperature,
   highlight/shadow handling. Camera: height, distance, framing
   headroom, focus target (eyes / hair strands / fabric folds),
   handheld breathing drift allowed, unmotivated push/pull/pan banned.
4. **Per-shot beats with timestamps**: each shot gets its seconds,
   framing, gaze, breath, shoulder/neck micro-movement. Wind builds
   gradually: flyaway hairs and hem first, then stronger.
5. **Hair as weighted bundles**: never "hair flowing" as one sheet.
   Different bundles respond to wind in sequence by weight and
   position, air visibly passing between strands, strands separate
   and settle at different times. Same for fabric: hem and folds
   follow the same wind with their own lag.
6. **Transitions hidden in occlusion**: cut at the moment hair sweeps
   across frame (or a hand passes the lens) so the occlusion masks
   the hard cut. Across the cut, hairstyle, costume color, light
   direction, and wind direction stay identical.
7. **Sound layer**: environment only unless asked — wind, vehicle,
   fabric rustle. State explicitly: no music, no dialogue, no
   narration, no subtitles/logo/watermark/border.
8. **Negative constraints, one full section**: no face change, no
   finger count change, no ear/jaw distortion, no hair clipping or
   clumping into a block, no costume style/color change, no second
   lead, no background person sharpening into focus, no camera
   teleport, no exposure flicker, no slow-motion smear, no plastic
   skin, no CG/anime feel, no over-smoothing or influencer filter.
   Restate the causal chain: wind → hair → fabric → environment
   vibration must stay physically continuous.

## Restraint rules

- Expression stays克制: gaze slightly past camera, slow eye lift,
  no posing at lens, no exaggerated smile.
- End while motion is still naturally continuing; never freeze-frame
  the last beat.
- Face detail follows Aiden's standard: small oval face, aegyo-sal,
  nose tip, natural lip color — bone specifics, never just "美女".

## Honest limits

- Single-instance method: the source post shows one video, no
  template, no failure cases, no parameter records. Treat quality
  claims (e.g. beating other models) as unproven until our own test.
- Long prompts cost reuse effort; keep a filled example per scene
  type on the production board as a case card.
- Night scenes: cap neon saturation, protect natural skin tone,
  wet-surface reflections and phone night-grain for realism.

## Aiden's standing rules that still apply

- Fixed characters keep their locked image; swap only what the user
  named. Monkey is a small macaque, never an ape.
- Deliver on the production board: task card, frame verification,
  case card with deviation recorded honestly.
- Never post without the user approving exact copy and media.
