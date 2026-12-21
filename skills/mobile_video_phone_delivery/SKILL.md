# Phone-ready video delivery

## Diagnose before you re-encode

- Probe the delivered file with `ffprobe` and record average bitrate, peak bitrate, keyframe count, frame rate constancy, resolution, audio sample rate and audio channels.

- Treat a high peak bitrate as the suspect when playback stutters even though the average bitrate looks modest.

- Treat sparse keyframes as a second suspect when seeking or resuming also stutters.

- Treat low sample rate mono audio as a third suspect when the picture and the sound drift apart on a phone.

- Check whether the file index sits at the front of the file before you blame the network or the phone.

## Re-encode for phone playback

- Re-encode on a single timeline instead of joining encoded segments without re-encoding.

- Hold the frame rate constant at 24 frames per second unless the source delivery already fixes a different constant rate.

- Keep 720p resolution when the source is 720p and the user asked for phone viewing.

- Cap total bitrate at or below 3.6 Mbps for a 720p phone delivery.

- Cap peak bitrate at or below 6 Mbps for a 720p phone delivery.

- Place a keyframe at least every 2 seconds so seeking and recovery stay cheap.

- Move the file index to the front with faststart indexing.

- Encode audio as stereo AAC at 48 kHz and 128 kbps.

- Deliver the re-encoded phone version as the primary copy for phone viewing and keep the original only as a separate full quality copy when the user needs one.

## Verify and report

- Probe the re-encoded file again and record the same numbers you recorded before the re-encode.

- Decode the re-encoded file end to end and extract frames to confirm it plays through without error.

- Report the before and after numbers for total bitrate, peak bitrate, keyframe count, audio format and index position.

- State plainly that phone playback confirmation still comes from the user when no phone test has run.

- Rework the encode again when any cap still fails instead of delivering the file and describing the failure as fixed.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Offer both the phone version and the original when the user also needs the file for a large screen or for further editing.

- Ask the user to confirm playback on the phone after the first phone delivery when a stutter was previously reported.

- Lower the peak cap further when the same phone still stutters after a delivery that already meets the caps above.
