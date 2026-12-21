# Muse Daily Video Generation

## Decide whether to generate or only write the prompt

- Use this skill when the user asks for a finished daily video file and not only for prompt text.

- Use `local-muse-daily-video-prompts` when the user asks only for prompt text or for a copyable prompt with no video generation.

- Treat a bare daily video request as a request for a finished generated video under the generation first mode that started on 2026-11-10.

- Do not use the prompt-only skill to satisfy a finished video request and do not use this skill to satisfy a prompt text only request.

## Lock the identity before you generate

- Read the current daily reference images before you plan the video and treat @Image1 as the face reference and @Image2 as the full body and outfit reference when both are present.

- Use the face lock baseline from the local face lock skill for the lock series only and keep the daily @Image1 reference separate from that baseline.

- Ask the user for @Image2 when it is missing instead of inventing an outfit and record that the outfit follows the written prompt until the image arrives.

- Keep the same face, hairstyle, skin tone, outfit and body proportions in every shot and write that lock into the prompt for each segment.

## Generate the first frame first

- Generate a still first frame in the exact aspect ratio of the finished video before you generate any video.

- Check the first frame against the reference images for face, outfit, framing and orientation and fix the frame before you spend a video generation on a wrong start.

- Use a portrait reference image only as a face and outfit source and never let its vertical framing carry into a horizontal video.

- Generate the video from the checked first frame so the opening shot wears the planned outfit and holds the planned framing.

## Plan for the fixed generator length

- Treat the generator output length as fixed at about 10 seconds and plan the requested length around that fact instead of promising an exact single take duration.

- Split a longer video into planned segments of about 10 seconds each and keep identity, outfit, scene and tempo continuous across the joins.

- Use a speed change or a crop only when the requested length is shorter than the generated length and check that the change keeps the key action readable.

- Extract frames from the finished video and compare face and outfit across the start, the middle and the end before you deliver it.

- Tell the user plainly when a video is spliced from segments or sped up to reach its length and name the shortfall you found instead of describing the result as one continuous take.

## Recover from a generator block

- Never resend a prompt the generator blocked without changing it first.

- Treat a prompt that fails twice with no video output as a prompt problem, not a generation failure.

- Name the most likely trigger before you retry, such as a named song title, a copyrighted lyric cue, or a long lip-sync line to a known song.

- Remove the named song title and any lyric cue from the prompt, and replace sung lip-sync with soft humming lip-sync or silent lip movement with the sound layer written explicitly.

- Keep the identity and outfit lock word for word when you change the song element, and change only the paragraph that caused the block.

- Tell the user the retry uses a changed prompt and name what changed, instead of saying you resent the same prompt.

- If the changed prompt is blocked again, drop the song element entirely and use room tone plus breathing only, then dub in post.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Offer to re-generate the first frame when the face or outfit drifts instead of trying to fix the drift in the video prompt alone.

- Offer a shorter video that fits one generator segment when the user wants a clean single take more than a longer spliced result.

- Send the video through the phone delivery encoding checks in `mobile_video_phone_delivery` when the user will watch it on a phone.
