# Viral Video Remake

## Watch the source and lock its structure

- Watch the linked video or GIF before you generate anything.

- Name the reference signature peak or signature move in one line before you generate anything, such as the explosion after a battery puncture or the continuous hip thrust like riding a motorcycle.

- Preserve that peak in the first remake and do not remove it or replace it with a safer version as the only first delivery.

- When the user names a viral dance or move, identify its signature move by watching the source, searching for its description or asking for its action description before you offer any alternative dance.

- Offer a safer version only as a second option beside the version that keeps the peak, and add one brief real life warning with it when the peak is dangerous to copy in real life.

- Describe the subject, the action beats, the rhythm, the loop point, the setting and the mood back to the user in one short paragraph.

- Keep the source structure and swap only the subject, the setting or the joke the user named.

- Note the loop length and the framing so the remake loops the same way.

## Lock the discriminators before you generate

- List the discriminators that decide whether the remake passes before you write the prompt.

- Add the signature peak or signature move to the locked discriminators and copy it into the prompt in concrete terms.

- Name the exact species and name the lookalikes to exclude, such as a small macaque and not a chimpanzee or a gorilla.

- Give the scale against a person, such as 5 to 6 metres tall and three to four times a person.

- Give the speed and the force in concrete terms, such as rapid alternating punches with motion blur, and translate a user phrase such as ten times faster into that concrete form.

- Give the gait and the body mechanics, such as a four-limbed gallop like a horse or a side stance with bouncing footwork, loose shoulders and turning hips.

- Copy the locked discriminators into the prompt and repeat the exclusions as negative constraints.

- State the locked discriminators in your reply so the user can correct one value instead of rejecting the whole video.

## Generate the loop and verify it

- Generate one 10 second source video in the target framing, such as vertical 720 by 1280 for a post or square 480 by 480 for a GIF.

- Cut the shortest clean loop, usually 1 to 3 seconds, where the end meets the start without a jump.

- Speed the loop up only when the motion still reads as too slow, and keep the file small enough to post directly.

- Check the loop length, the dimensions, the file size and the full loop before you deliver it.

- Deliver the GIF together with the source video and name the loop length, the dimensions and the file size in your reply.

- Check the task status first when a generation fails and never repeat the identical failed call right away.

## Measure first, then write the prompt (adopted 2026-12-13 from Eric @LiEvancool tutorial #2)

- Before writing any remake prompt, measure hard numbers with ffprobe/ffmpeg: exact duration, dimensions, fps, one-shot vs cuts, a contact sheet (fps=2, tile), and the audio track's BPM and strong-beat timestamps. Never estimate seconds, cut points, or beats by eye.
- Lock framing with coordinates: read head-top / eye-line / shoulder positions as percentages of frame height on key frames, state whether the camera or the subject moves, add "fixed camera, no digital zoom" when true, and pin one constant anchor detail to prevent face/costume drift. Declare viewer-perspective orientation up front to avoid left/right flips.
- Pick the prompt tier by shot type. Close-up/selfie/micro-expression: long physiological detail (skin, blink timing, breath, imaging defects like grain and motion blur). Full-body dance/multi-cut/segmented: shorter strong-verb timeline per segment, weight on limb actions, cut points, and beats; appearance detail dilutes action and beat-sync.
- Translate empty words into executable instructions: no "高级感/氛围感/绝美/流畅/8K"; write focal depth, light direction and color temperature, bone-structure details, 1x speed with weight landing and motion blur, phone-camera look with light compression instead of HDR sharpening.
- Check the first frame for source artifacts before using it as reference: stickers, watermarks, platform UI. Regenerate a clean first frame when contaminated. When cutting segment continuation frames, avoid blink frames; shift a few hundredths of a second for open eyes.
- Always write an explicit sound layer, even for quiet clips (room tone, breath, no music). For copyrighted hot songs, generate with a same-BPM instrumental placeholder, then paste the original track back aligned to the first beat.
- Reference image filenames must be plain English letters/digits/underscores; Chinese filenames can fail the generation queue.
- High-energy dance: remove handbags and mirror walls from the scene description; they deform or spawn unsynced doubles. Write same-color safety shorts under spinning skirts.
- When a remake misses, fix only the one deviated dimension (camera push, face drift, beat offset) and keep the rest; do not redo the whole prompt when the framework is right.
- Weak cases to avoid or restructure: long Chinese dialogue (lip-sync drift), >20s complex group dance long takes (cut 6-10s highlight), big mirrors plus intricate hand close-ups, expecting native 4K/60fps (cap is 720p/24fps).

## Deliver it ready to post

- Offer a few short caption options in the language the user writes in, in different styles, and name your pick as a suggestion only.

- Wait for the user to pick a caption and never pick one for the user later when the user has not replied.

- Do not post the GIF or the caption without the user approving the exact copy and media.

- Use Social Publishing when the user asks you to publish or schedule the post.

## Available connectors

- Runway for generating the source video and checking the generation task status.

- Use connector search to find other connectors and skill search to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with Custom Connectors and MCPs, or build a custom connector.

## Alternatives for better results

- Offer a still frame of the swapped subject first when the look is uncertain so the user can approve it before you spend a generation.

- Offer a slower loop first when the motion is hard to read at full speed.

- Offer a different source moment as the loop when the first loop has no clean join.
