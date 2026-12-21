---
name: video_remake_1to1
description: Remake a viral reference video 1:1 with Muse video generation. Measure hard numbers first (duration, cuts, coordinates, beats), pick the prompt tier by shot type, avoid the five engineering pitfalls, segment and stitch. Use when the user sends a reference video and wants the same video with a swapped subject, or asks to replicate a viral clip.
---

# 1:1 Viral Video Remake

Method distilled 2026-12-13 from Eric @LiEvancool's tutorial
《用 Muse 1:1 复刻爆款视频｜实拆 10 条案例，4 步法与 5 个硬坑》
(https://x.com/LiEvancool/status/2129942885785325971), rewritten in our
own words for Aiden's workflow. Core claim: never ask a multimodal model
to reverse-engineer a prompt from the raw video — it returns semantic
summaries and empty words ("高级感/绝美/流畅"), and the video model
fills the gaps randomly: face drift, camera push-ins, slow motion.
Measure seconds, cut points, coordinates, and beats with scripts first,
then translate them into executable camera/physics instructions.

## Step 1 — Measure hard numbers before writing anything

Run `python3 scripts/inspect_video.py <reference.mp4>` (needs ffmpeg).
It reports exact duration, dimensions, fps, segment count, a contact
sheet (2 fps tiles), a clean first frame, and audio BPM + strong-beat
timestamps. Also judge from the contact sheet whether the source is
one continuous shot or multi-cut, and where the cuts are.

- Get the source file locally first. X/YouTube public links: yt-dlp.
  Douyin links hit cookie/risk controls; ask the user to save the MP4
  on their phone/computer and upload it instead.
- Muse video caps: 10s per segment, 720p, 24fps. Anything longer
  splits into segments; never promise native 4K/60fps.

## Step 2 — Read coordinates and real defects

- Lock framing with coordinates: on key frames, read head-top, eye-line,
  and shoulder positions as percentages of frame height. State whether
  the camera moves or the subject moves. When true, write "fixed
  camera, no digital zoom" into the prompt. Pin one constant anchor
  detail (a strap, a hairpin, a logo position) to prevent face/costume
  drift. Declare viewer-perspective orientation up front so left/right
  never flips.
- Copy real imaging defects to kill the plastic look: high-ISO grain
  in shadows, motion blur on fast hands, uneven blink intervals,
  shadow side on nose/jaw. Write head turns in human order: eyes move
  first, eyelids lag half a beat, head follows, shoulders assist,
  hair and clothing settle last.
- Sweep the first frame for source artifacts: stickers, watermarks,
  platform UI burned into the frame. If contaminated, regenerate a
  clean first frame from an 80–120 word English photography description
  of subject + scene + opening composition, then use that as reference.
- When cutting segment continuation frames, avoid blink frames; shift
  a few hundredths of a second for open eyes.

## Step 3 — Pick the prompt tier by shot type

Longer prompts are not more faithful. Detail placed wrong dilutes
action weight and beat-sync.

- **Micro-physiology tier** — close-up / extreme close-up / selfie /
  micro-expression, one shot, ≤10s: long prompt (roughly 1,200–3,500
  Chinese characters). Order: opening lock sentence (reference image
  is frame 0; lock bone structure, makeup, hair, costume, composition,
  exposure, background layers; exact seconds, aspect, 24fps, one shot;
  viewer perspective) → subject and scene with light color temperature
  and direction → coordinates and camera → per-second micro-action
  timeline (gaze, blinks, breath, lips, head/shoulder lag) → imaging
  defects → sound layer → negative constraints.
- **Strong-verb tier** — full-body dance / multi-cut / outfit-change /
  segmented >10s: short prompt per segment (roughly 500–1,200
  characters). Order: opening lock sentence (segment 2+ adds a
  continuation sentence: same person/costume/hair/scene/light, action
  continues from previous tail frame) → one-line subject and scene →
  strong-verb timeline keyed to beats/seconds (step, turn, hair whip,
  freeze point, direction, amplitude, landing) → cut instructions with
  timestamps and post-cut framing coordinates → sound layer with BPM
  and strong-beat times → negative constraints.

Translate empty words into executable instructions:
- 高级/电影感 → focal depth falloff, single-side soft window light,
  slightly cool white balance, shadow detail, high-ISO grain.
- 氛围感 → concrete color temperatures and light sources, flyaway
  hairs, background bokeh.
- 绝美/网红脸 → face shape, eye shape, double eyelids, nose bridge,
  lip color — bone-structure details.
- 动作流畅 → 1x speed, no slow motion, weight landing, freeze points,
  hair-whip angle, motion blur.
- 超写实 8K → the opposite: phone front-camera look, 720p light
  compression, visible pores, handheld breathing drift, no HDR
  sharpening.

## Step 4 — Dodge the five pitfalls, then stitch

1. Reference image filename with Chinese characters can fail the
   generation queue (HTTP 400). Plain English letters/digits/
   underscores only; upload image first, prompt second.
2. 10s hard cap per segment. Longer sources split at original cut
   points; one-shot long takes split at action pauses/breath points,
   next segment continues from the previous tail frame (snapshot
   continuation in our pipeline).
3. Native audio exists but the original song cannot be uploaded.
   Always write an explicit sound layer — quiet clips still need room
   tone, breath, "no music". Copyrighted hot songs: generate with a
   same-BPM instrumental placeholder, then paste the original track
   back aligned to the first beat.
4. 720p/24fps native cap. Write action timing in real seconds, judge
   quality at 720p/24fps, spend prompt weight on executable look
   instructions instead of "4K".
5. Violent motion plus handbags or corner mirrors breaks: bags
   teleport/deform, mirrors spawn unsynced doubles. Remove handbags
   and mirror walls from high-energy dance scenes; write same-color
   safety shorts under spinning skirts.

Stitch segments with ffmpeg concat, fully re-encode with matched audio
parameters, and verify the result end to end including the final
seconds before delivering.

## Targeted rework, not redo

When a remake misses but the framework is right, compare the source
contact sheet against the failed output, name the one deviated
dimension (camera push, face drift, beat offset by half a beat), fix
only that in the single segment's prompt, and keep everything else.

## When not to use this

- Long Chinese dialogue/monologue: lip-sync drifts. Use closed-mouth
  micro-expressions plus post dubbing.
- >20s complex group dance long takes: drift accumulates across 3+
  segments. Cut a 6–10s highlight instead.
- Big mirror reflections plus intricate hand close-ups: simplify to
  large-outline actions, drop the mirror.
- Native 4K/60fps commercial delivery: out of Muse's cap; this is
  for creative testing, account seeding, animated storyboards.

## Aiden's standing rules that still apply

- Fixed characters keep their locked image (道源祖师: smooth flawless
  skin, lengthened neck, white hair/beard, 青衣; monkey: small
  macaque, never ape). Swap only the subject the user named.
- Preserve the reference's signature peak/move; do not sanitize first.
- State the locked discriminators in the reply so the user can correct
  one value instead of rejecting the whole video.
- Never post without the user approving exact copy and media.

## Borrowed additions (reviewed 2026-12-14, user-approved)

From masonmosen/muse-video-prompt-skill (MIT, reviewed read-only; not
installed — it overlaps this skill and would fight for triggers):

- **Six-field prompt skeleton** as a completeness check before
  generating, whichever tier: duration/aspect → subject → scene →
  beat timeline → camera language → sound/dialogue → restriction
  list. If a field is empty, that is where the model will improvise.
- **Case cards**: after each delivery, record prompt essentials,
  result, deviation from reference, and the one lesson. Negative
  cases count double — a face-drift failure card prevents repeats.
  Keep cards on the production board task notes.
- **POV life-flow and talking-head variants**: for first-person or
  口播 clips, lock the camera to the subject's hand/eye line, keep
  background motion continuous, and write dialogue in short lines
  with breath pauses; long monologue still goes to post dubbing.
- **Honest model limits**: face-lock is weak across segments;
  never promise identity permanence. Anchor details plus snapshot
  continuation are mitigation, not guarantee.

From LuoJiangYong/muse-video-skill (MIT, reviewed read-only; not
installed — its pipeline targets third-party models and ad films):

- **Lightweight pre-production pass** before segment 1 of any
  multi-segment or original (no-reference) piece: one-line concept,
  per-segment storyboard beats, art direction (palette, light,
  costume), sound plan. Five minutes here prevents rework later;
  skip the full six-role crew for 10s vertical clips.
- **Reference assets with a citation chain**: every reference image
  or clip gets a name and a note of what it locks (face, costume,
  scene, motion). Prompts cite assets by name so swaps stay
  deliberate, never accidental.
- **Technique index over case hoarding**: when a reference works,
  file the transferable technique (coordinate lock, anchor detail,
  beat-cut pattern), not just the video. Techniques compound;
  bookmarks don't.

## Borrowed additions (reviewed 2026-12-14, user-approved)

Source: Better-Muse-Video-Generate-Skill (github.com/realyoking/Better-Muse-Video-Generate-Skill), via 7ik. @777iiikk post 2026-12-14. Methods paraphrased, not copied.

- **Three-view character sheet before first shoot**: for a new recurring character with no reference image, generate front/side/back turnaround first, locking glasses, hairstyle, outfit details; use it as the reference asset (cite by name) for every segment. Reduces face drift vs text-only makeup description.
- **Pinyin pronunciation annotation**: dialogue lines carry Mandarin pinyin annotation for easily misread characters; keep each spoken line short. Pairs with post-dubbing workflow (separate TTS track) adopted 2026-12-14.
- **Pre-confirm storyboard for long/multi-segment pieces**: before generating, present script lines, per-beat durations, and camera moves for Aiden's nod; saves quota on pieces over ~20s. Skip for single 10s clips where speed matters.
- Honest limit (author-admitted): these reduce face-drift probability, they do not guarantee consistency; frame-check verification still required.

## Borrowed additions 2 (reviewed 2026-12-14, user-approved)

Sources: Character Anchor Skill (github.com/hechucaixuanzhi/character-anchor-skill) and Character Continuity (github.com/Nagacash/character-continuity-skill), via 小洛 @lwssfxhj post 2026-12-14. Methods paraphrased, not copied.

- **Golden reference gallery per recurring character**: keep four approved references — front closeup, left closeup, right closeup, full-body face-visible — as the character's asset library （道源祖师/小猕猴/大圣）. Cite the relevant reference by name in every segment prompt. If the set is incomplete, warn about drift risk before generating.
- **Drift is gradual**: face change accumulates a little per shot and is invisible until assembly. Continuity check therefore compares each new segment against the golden references (not only against the previous segment): face shape, age presentation, signature marks, costume, props. Any mismatch = rework that segment only.
- **Candidates quarantine**: outputs that fail the continuity check go to a candidates folder, never mixed into approved deliverables.
