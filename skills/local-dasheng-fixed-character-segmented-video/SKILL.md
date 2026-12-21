# Fixed-Character Segmented Video

## Plan the segments

- Confirm the total length and the format with the user before you generate anything.

- Split the total length into 10 second segments and keep at most 6 segments in one delivery.

- Write one short plan that lists each segment with its scene, its action beats, its expression and its camera.

- Copy the locked character description word for word into every segment prompt and keep the same negative constraints in each one.

- Use [Avatar Dance Videos](/opt/muse/skills/avatar-dance-videos/SKILL.md) when the user asks for an existing catalog dance for the avatar instead of a new bespoke video.

## Generate the first segment and continue from snapshots

- Generate the first segment from the locked character description and the plan for that segment.

- Continue each later segment from the previous segment's final frame or snapshot and use a short continuation prompt that carries the same character, scene, expression and camera.

- Never regenerate a later segment from the reference portrait alone because that breaks the motion and reads as a splice at the join.

- Keep the aspect ratio and resolution the same across every segment.

## Handle a failed segment without looping

- Treat an internal error or a 500 error as a transient service failure and not as a problem with the prompt.

- Check the generation task status or recent results first when the tool offers that check and do not assume a failed call produced nothing.

- Do not re-run the identical failed segment immediately after a failure.

- Tell the user plainly that the service failed, keep the segment plan unchanged and retry with a fresh attempt after a pause or when the user asks you to try again.

- Report which segments are complete, which failed and which have not started yet.

## Stitch and verify before delivery

- Stitch the finished segments in order into one file.

- When you fuse segments from different sources, such as a still image cover plus video segments, normalise the audio first so sample rate and channels match across every source, then re-encode the whole output instead of copying the segments together.

- Verify the total duration and the resolution before you deliver the file and confirm the join between segments plays without a jump cut.

- Verify playback through the full duration before delivery, including a frame near the end, and do not call the file final after checking only the opening seconds.

- Deliver the stitched file and name the total length and format in your reply.

- Redo a single segment from the previous segment's snapshot when the user asks for a change and keep the other segments unchanged.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Offer one shorter single segment first when the service has just failed so the user can see that it is responding again before you rebuild the full set.

- Offer a still image of the character in the scene when video generation stays unavailable so the user can approve the look before you spend more generation attempts.
