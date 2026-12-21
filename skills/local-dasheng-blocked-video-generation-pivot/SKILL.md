# Handle a Blocked Video Generation

## Recognize a block and stop retrying it

- Treat a failed `media.generate_video` call with no usable result as a possible content block and check the task status first when the tool offers that check.

- Treat an internal 500 error as a transient service failure and retry only as a fresh attempt after a pause instead of pivoting.

- Do not run the same prompt again right away and do not change one word and run it again to test whether the block lifts.

- Count a changed action, a changed character or a changed style as a new request and count a reworded version of the same character and action as the same blocked request.

- Stop after the first block on one request and move to explaining it when the user has not chosen a new direction.

- Treat the block as lasting for the whole conversation when the character and the action stay the same, even when the user sends the same combination again in a new message with new wording.

- Do not call `media.generate_video` again for that combination after the first failure, even when the user rephrases it as a new request.

- Do not offer the same pivot menu again word for word when the user rephrases the blocked request instead of picking a pivot.

- Restate in one short sentence that the combination stays blocked and ask the user to pick one of the pivots already offered or to name a genuinely different direction.

## Explain the block in plain terms

- Tell the user the generation tool refused the request and that the tool returned no detailed reason when that is what happened.

- Name the combination that failed, such as a named real person's likeness doing a specific copyrighted move, instead of guessing which single word caused it.

- Say plainly that rewording the same combination may still fail and that you will not keep spending attempts on it.

- Keep the explanation short and in the language the user writes in.

## Offer pivots the user can choose

- Offer two or three concrete pivots that change one element at a time, such as a generic character instead of the named real person, a different action with the same energy, or a still poster instead of video.

- Change the blocked element in each pivot you offer, such as replacing a named real person with a generic character, so the pivot does not repeat the combination that failed.

- State for each pivot what stays the same and what changes, including whether the face, the style and the framing stay the same.

- Wait for the user to pick a pivot before you generate again and never pick the pivot for the user.

- Offer an animation style version and a live action version as separate choices when the user cares about a real person's face.

- Before you offer or draft a post about a real news event, check the basic facts with `browser.search`, such as who was involved, each person's age, where it happened and what happened.

- Do not take the label for the event from the user's wording alone, such as calling it school bullying or calling an adult victim a child.

- Leave a fact out of the draft when you cannot verify it and say plainly that you could not verify it.

- When you find that an earlier label was wrong, correct it explicitly in your next reply and name the correct facts before you offer the draft.

## Generate the chosen pivot and name what changed

- Generate only the pivot the user picked and keep every other part of the request unchanged.

- Name the change in your delivery reply, such as an animated generic character instead of the named real person, so the user is not surprised by a different face or style.

- When a pivot the user picked turns out to be blocked, explain which element blocks it and offer a different pivot instead of repeating the same menu.

- Deliver the source video and the loop or GIF the user asked for and name the length, the dimensions and the file size when you cut a loop.

- Offer caption options as suggestions only and wait for the user to pick one.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Offer a still image of the pivoted character first when the new face or style is uncertain so the user can approve the look before you spend a video generation.

- Offer the closest unblocked action first when the user mainly wants the energy and not the exact move, such as a staff strike or a transformation instead of an energy wave.

- Offer a shorter single segment first when you pivot to a longer video so the user can confirm the new direction before you build the full length.
