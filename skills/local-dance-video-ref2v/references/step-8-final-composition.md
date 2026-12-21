# Step 8 — Final composition

When the user chooses to finish (step 7), use `mix_clips` to compose the final video:

- Concatenate all generated segments in order: `videos: [{url: segment1}, {url: segment2}, ...]` (or a single `video` if only one segment exists).
- **Do NOT call `generate_music`** or add a separate BGM track. Keep the segments' own in-clip audio (tempo-matched music from ref2v). That audio must stay a musical bed that matches the dance — not percussion / accent-strike SFX.
- name: `final_dance_video`, entity_type: `final_videos`.
- Explain the result to the user (segment count, total length, how it was composed).
