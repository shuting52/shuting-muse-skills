# Step 6 — Verify and retry

After each segment is generated, verify it with `recognize_video` before moving on:

- **Same person**: the dancer is clearly the same character as the reference (identity, face, outfit).
- **Leg rule / camera**: for real-person characters the full body is complete (not cropped) and the legs are lengthened only via the consistent slight low-angle up-shot (about 10–20°); the chosen framing (full-body / half-body) and camera position are consistent.
- **No slow-motion / no still frames**: the pace matches the locked tempo — constant motion, no frozen pauses.
- **Sufficient time per move (mandatory)**: every key move is given enough time to be read — no cramming, no rushed transitions; the pacing follows real action-performance logic (anticipation → execution → completion) and the time budgets in the locked style pack section, not a dense move-per-0.5s stack. If the video looks like several moves are squeezed into one beat, treat it as a pacing failure and retry.
- **Video-reference mode**: the moves follow the uploaded dance video (same style/tempo/energy).

If a check fails, retry the segment — up to **2 retries** — using the retry phrases below. After multiple retries, honestly report if the reference tempo feel still cannot be reached and give improvement options (see `references/notes.md`).

## Retry phrases
- 1st retry: prepend `FASTER: previous attempt was too slow, keep ~{BPM} BPM with constant motion — tighten the transitions and keep the beat, but keep each move's full time window so every move stays readable (no cramming).` and strengthen the PACE LOCK wording.
- 2nd (last) retry: strengthen further (e.g., raise the movement-density wording to "constant motion with no dead air between moves — but still one move at a time, each with its full time window") and suggest the user provide same-tempo audio for best beat-matching.
- **Video-reference mode retry**: on motion mismatch, retry with clearer wording of the uploaded moves (e.g. "perform the exact moves from the uploaded reference video: {itemized moves}") — never switch to fresh choreography unless the user asks.
