# Muse 视频 1比1复刻

## When to use this skill

- Use this skill when the user sends a reference video and asks to copy it 1 to 1 in Meta Muse Video.

- Use this skill when the user asks to reverse engineer a viral short video into a prompt.

- Use this skill when a Muse Video output drifted from the original and the user asks for a targeted fix.

- Use this skill when the user sends a photo and asks for a one shot realistic video in the same style as the long template in the other chat. That request uses the micro physiology template in this skill.

- Use this skill when the user asks for a girl group livestream dance （团播/女团热舞）, a split screen dance PK （双屏连麦 PK), or compositing two single dancer clips with a PK health bar overlay. That workflow lives in `references/troupe-pk.md`.

- Do not use this skill for original video planning with no reference video. Use `muse-video` for planning and `muse-video-prompt-skill` for a general six part prompt workflow instead.

## Core rule

- Never guess duration, cut points, coordinates or BPM from watching alone.

- Measure every hard number with a script first, then write the prompt.

- Translate every abstract praise word into a camera or physics instruction before it enters a prompt.

- Keep the prompt in the range that fits its shot type. A close up can carry detail. A dance or multi cut piece must stay short and put the weight on body movement and rhythm.

- Treat matching action order as a starting point only. A replication matches only when amplitude, timing and background also match at the same timestamps.

## Four step workflow

- Step 1 is forensics. Get the real width and height, exact duration, frame rate, whether it is one continuous shot, a timestamped contact sheet, and a separated audio track.

- Step 2 is reading coordinates and real flaws. Read head and eye positions on a 10 percent grid, lock two or three constant anchors, and note grain, motion blur, uneven blinks and shadow falloff.

- Step 3 is routing by shot type. Send a close up or selfie to the micro physiology template. Send a full body dance, multi cut piece, outfit change or a piece over 10 seconds to the strong verb template.

- Step 4 is checking the five Muse hard limits before upload. Fix the file name, the segment length, the sound layer, the expected resolution and the risky props before generating.

## Step 1 measure the hard numbers

- Ask the user for the source MP4 file when it is not already in the chat. A phone or computer saved MP4 skips download trouble.

- Save the source under a pure ASCII file name such as `source.mp4`. Do not use Chinese characters in any file name that will be uploaded.

- Run `scripts/forensics.sh <source.mp4> <output_dir>` when ffmpeg is present. It writes the probe result, a clean first frame, a contact sheet, a grid overlay frame and a 16k mono WAV.

- Read the probe result yourself. Record width, height, frame rate, exact duration to two decimals, and whether the audio is silence, breathing, pure music or a vocal song.

- Use yt-dlp only for a public X or YouTube link. Do not use it for a Douyin in site link. Douyin web checks a fresh Cookie and blocks a direct command line pull, so ask the user to save the MP4 instead.

- If the first frame is black, blurry or caught mid blink, move forward frame by frame until the eyes are open and clear, then use that frame as frame 0.

## Step 2 read coordinates and real flaws

- Overlay a 10 percent grid on the key frames and read the numbers. Record head top as a percent of frame height, the eye line as a percent range, each eye as a percent of frame width, and the shoulder line as a percent of frame height.

- Record the same numbers at the middle and end of the shot. Say whether the change came from the camera moving or from the person leaning forward or back.

- Write the camera state in plain words. Say fixed tripod, fixed phone mount or handheld light breathing drift, and add no digital zoom and no cut for a one shot piece.

- Pick two or three constant anchors that never change in the original, such as a thin black strap on the left shoulder, a small brown mole on the right cheek or a thin gold collarbone chain. Repeat them word for word in every segment of a long piece.

- Note four real imaging flaws. Look for high ISO grain in the shadows, light motion blur on a fast hand, uneven blink gaps, and where nose and jaw shadows fall.

- Write head movement in living order. The eyeballs move first, the eyelids follow half a beat later, the head turns after that, the shoulders lift slightly, and hair and clothing lag half a beat behind.

- Check the first frame for two hidden traps. A sticker, mosaic or platform watermark in the original must not be copied into the new first frame. A segment start frame caught mid blink must be moved a few hundredths of a second to a clean open eye frame.

## Step 3 route by shot type

- Choose the micro physiology template for a one shot close up or extreme close up under 10 seconds, a selfie, or a piece built on micro expression and breathing. Keep it between 3000 and 8000 words (her 2026-12-15 spec, superseding the older 1200 to 3500 range; see the addendum in `references/agent-commands.md` for her strict 8 item breakdown and 5 item rework outputs).

- Choose the strong verb template for a full body dance, a multi cut piece, an outfit change, a product try on, or any piece over 10 seconds that must be split. Keep each segment between 1500 and 3000 words and put the weight on body movement, weight transfer and cut rhythm.

- Fill the template from the measured numbers, not from memory. Every time axis must cover 0.00 seconds to the end of the segment with no gap.

- Write all left and right directions from the viewer point of view and say so once at the top of the prompt.

- If the original first frame has a watermark or sticker, or the user wants a different face, first write an 80 to 120 word English photographic description from the subject, scene and opening composition, generate a clean first frame in Muse Image or Nano Banana Pro, then run image to video with that frame.

## Pin dance movement and state the ceiling

- State the capability ceiling before generating a full body dance. Image to video receives a first frame and text only, so it cannot ingest the original motion data and cannot guarantee frame by frame 1 to 1 movement.

- Offer a motion transfer route when the user needs exact movement, and let the user choose that route, a text driven approximation, or no generation before you spend a generation.

- Build a beat sheet at least every 0.5 seconds for a dance. Record the pose, jump or knee lift height, stance width, arm angle and wave timing, head direction, and the background anchors visible at that timestamp.

- Write amplitude in measurable terms tied to the frame or body, such as knee height against hip height or feet leaving the ground, instead of words like energetic or powerful.

- Pin each large movement to its start and end second, and name what must not happen early, such as an arm wave starting before the stance widens.

- Lock the background as its own repeated instruction, naming the fixed structures and lighting that must stay in place for the whole shot.

## Step 4 check the five Muse hard limits

- Check the first frame file name. It must be pure ASCII letters, digits and underscores, such as `v01_first_frame.png`, and the image must be uploaded before the text.

- Check the length. One Muse Video output has a hard cap of 10 seconds. Split anything longer at a real cut point first, or split a single shot evenly, and reuse the subject and outfit locking paragraph word for word in every segment.

- Check the sound layer. Always write it explicitly, even for a quiet piece. State room tone, breathing, exact second foley and whether there is music, a pure beat at the measured BPM, or no music and no dialogue.

- Check the resolution expectation. Muse Video outputs natively at 720p and 24fps. Write the action rhythm in real seconds and judge the result at that resolution. Do not spend prompt weight asking for 4K or 60fps. Upscale after generation if higher clarity is needed.

- Check risky props and mirrors. Remove a small handbag from a high energy dance, avoid a large wall mirror that can spawn a second body, and write same colour safety shorts explicitly under a spinning short skirt.

## Compare the output before delivering

- Extract frames from the original and the generated output at the same timestamps, at least every 0.5 seconds for a dance, and compare them side by side before you deliver.

- Check amplitude, movement timing, stance, arm position and background at each sampled timestamp, not only whether the same actions appear in the same order.

- Report each remaining gap in plain numbers or timestamps, such as a knee lift reaching half the original height, an arm wave starting one second early, or a background structure changing mid shot.

- Never claim the actions match or the piece is 1 to 1 when the comparison shows smaller amplitude, shifted timing or background drift. Present the flawed output with its gaps and let the user choose a rerun, acceptance, or a motion transfer route.

- Change only the prompt lines tied to a named gap on a rerun, and keep the lines that already matched exactly as they were.

## Deliver in one package

- Deliver a short original breakdown first. Give the measured spec, the core lock that decides likeness, the watermark or sticker already removed, and the Muse reminder that applies to this piece.

- Deliver plan A as an image to video prompt that locks frame 0 with the uploaded reference image and gives its pure ASCII path.

- Deliver plan B as a pure text to video prompt for a clean face swap version.

- Deliver a clean first frame prompt in English when the original first frame needs replacing.

- Deliver the full prompt as copy ready text. Do not shorten it into a summary in the delivery message.

- For a piece over 10 seconds, deliver one prompt per segment and a concat command to join the finished segments. Keep the segment files in order and keep the audio alignment step separate.

## Fix a drifted output without rewriting

- Ask the user for the original video, the Muse output video and the exact prompt used last time, plus the one drift they saw with their own eyes.

- Pull the same second frame from the original and from the Muse output and compare them side by side. Name the single drifting axis, such as composition coordinates, camera push, a lost anchor, movement range, skin texture or sound timing.

- Change only the one or two paragraphs that caused that drift. Keep every paragraph that already matched exactly as it was.

- If the original itself hits a Muse physics limit, such as a large mirror double, a fast small bag, or long Mandarin dialogue with drifting lip sync, say which element to drop or move to post production instead of stacking more adjectives.

- Output a change list that names each changed line and why it changed, then the full updated prompt.

## When not to use this method

- Do not force this method on a long Mandarin voiceover or dialogue drama. Muse Mandarin pronunciation is weak and long lines drift. Use a closed mouth micro expression or silent lip movement instead, then dub in post.

- Do not force this method on a complex multi person dance longer than 20 seconds. Face, outfit and background drift builds up across three or more segments. Cut a 6 to 10 second highlight instead, or hide the joins with real cut rhythm.

- Do not force this method on a large mirror reflection plus complex close hand magic. Mirror doubles and fast finger swaps are high frequency failure zones. Drop the mirror and simplify the hand work to large body movement.

- Do not force this method on a commercial piece that needs native 4K 60fps. Use Muse to test the idea and validate the viral angle, then shoot it or use a higher resolution model for final delivery.

## Girl group troupe and split screen PK

- Read `references/troupe-pk.md` before any troupe or PK piece. It carries the model selection boundaries (Muse vs Seedance vs Kling Motion Control vs Wan vs Vidu), the seven experiment conclusions, the three master templates, the director agent instruction and the do not force list.

- Hold four bottom lines. First frames are empty handed with zero text. A troupe defaults to three dancers in a vertical triangle, five only in 16:9. A PK is generated as two separate 9:16 single dancer clips and composited in code, never squeezed into one half width frame. Health bars, danmaku and countdowns are post overlays, never drawn by the video model.

- Never write turn taking into one shared frame, such as team A dances while team B stands still. Same frame dancers get pulled into mirrored unison. Split turn based PK into separate shots or a split screen composite.

- Sync both PK sides to the same BPM and the same rush to camera second (128 BPM, 6.80s in the master template) before generating either side.

- Composite with `scripts/pk-compose.sh <left.mp4> <right.mp4> <out.mp4> [hud.png|-] [bgm.mp3|-]`. It builds a 1080x1920 canvas, each side 538x1260 at y=240 with a real 4px white centre line, and takes an optional transparent HUD and BGM. The tutorial command in the reference has no centre line and a hard coded 10 second canvas; the script fixes both.

## Reference files

- `references/translation-table.md` abstract word to executable instruction table.
- `references/forensics.md` hard number commands, first frame traps, scene cut and BPM notes.
- `references/micro-template.md` and `references/strong-verb-template.md` the two routing templates.
- `references/pitfalls.md` the five Muse hard limits.
- `references/agent-commands.md` the two copy ready agent instructions (full breakdown, targeted rework).
- `references/troupe-pk.md` girl group troupe and split screen PK masters.
- `references/cases.md` the ten sampled cases and sources.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Related skills

- `muse-video-prompt-skill` for the general Muse Video six part prompt, generation, stitching and frame verification loop.

- `muse-video` for original video planning, script and storyboard work with no reference video.

- `local-image-prompt-reverse` for reversing a still photo into an image prompt when the user sends a photo instead of a video.

- `local-lapian` for shot by shot film analysis when the user asks for a full breakdown rather than a Muse prompt.

## Websites

- [FFmpeg documentation](https://ffmpeg.org/ffmpeg.html) for ffprobe, frame extraction, contact sheets and lossless concat. Carry the exact filter or probe question into `browser.browse` and verify the option names there.

- [yt-dlp repository](https://github.com/yt-dlp/yt-dlp) for public platform download and Cookie handling. Carry the source site and failure text into `browser.browse` and verify current support there.

## Alternatives for better results

- Use a motion transfer workflow instead of text driven image to video when exact dance amplitude and timing matter more than a fast approximation.

- Cut a 6 to 10 second highlight from a long dance instead of forcing the whole piece, because shorter segments drift less in face, outfit and background.
