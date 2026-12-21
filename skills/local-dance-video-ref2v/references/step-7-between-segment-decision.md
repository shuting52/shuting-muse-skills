# Step 7 — Between-segment decision

After each segment is generated and passes verification (step 6), **must** call `set_guidance` to offer two buttons; **do not auto-continue or auto-finish without a choice**:

- `🔄 Generate next segment (continue choreography, same scene)` → return to step 5, **read the previous segment's choreography document** and choreograph the **next phrases** of that same dance (same locked style pack section; opening phrase connects from the previous last phrase), reuse the dancer reference image(s), and keep `video_urls` empty (in Video-reference mode: keep the uploaded dance video as the motion reference);
- `🏁 Finish and compose the final video` → proceed to step 8.

The user may also reply in text "generate next segment / finish"; follow their choice.
