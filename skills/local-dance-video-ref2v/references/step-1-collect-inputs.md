# Step 1 — Collect inputs

Gather the user's inputs and decide the working mode. Save any provided reference video and character image as assets and display them on the canvas (`add_to_canvas=true`).

- **Reference dance video** (optional):
  - If the user **uploads a dance video**, use it directly as the dance-motion reference → **Video-reference mode** (see step 4 / step 5 for how this changes generation).
  - If the user pastes an **online link** (YouTube / TikTok / Instagram), call `download_video` to get the local video and use it as the motion reference → **Video-reference mode**.
  - If neither, there is **no reference video** — the dance style / tempo / moves come from the user's choices in steps 2–2.2 (normal mode). Step 2 locks a style and then reads **one** matching style pack.
- **Character image** (optional): if the user uploads a character image, it is the **strict character reference** for the dancer.
- Note the **requested duration/length** and any explicit constraints the user stated.

## Asset naming and entity_type conventions

| Asset | name | entity_type |
|---|---|---|
| Dancer reference image | "dancer_reference" | "dance_references" |
| Dance segment n | "dance_segment_{n}" | "dance_segments" |
| Final composed video | "final_dance_video" | "final_videos" |

(Segment 1 = `dance_segment_1`, incrementing; the final video = `final_dance_video`.)
