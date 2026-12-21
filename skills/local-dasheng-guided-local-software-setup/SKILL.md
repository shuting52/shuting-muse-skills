# Guided Local Software Setup

## State the boundary and the plan

- Say plainly at the start which parts you can do in the browser and which parts only the user can do on their own computer, such as running an installer, approving an operating system prompt, or changing a desktop app setting.

- Name the end state you are guiding toward and the smallest first step, then stop and let the user take that step.

- Give one step at a time when the user says they do not know the software or asks to be led step by step, even when the full sequence looks short to you.

- Ask for a screenshot after each step that changes what is on screen, and base the next step on what that screenshot actually shows.

## Hand downloads to the user

- Give the user a direct download link to click themselves whenever the file must land on their computer, and name the exact file they should get, including version and platform words in the filename.

- Never click a download for the user through a browser task or a browser extension and then describe the file as downloaded to their computer, because that download can land in agent-side storage instead of their download folder.

- Explain that limit in one sentence when the user asks you to click the download for them, then give the direct link and the exact filename so their own click puts the file in their own downloads.

- Treat a browser task download receipt as proof only of an agent-side file, never as proof of a file in the user download list.

- Confirm the download from the user's side before moving on, such as the filename visible in their download list or a screenshot of the installer prompt, and do not claim success before that confirmation.

- Pick the right asset for the user's platform yourself by reading the release page first, so the user only has to click one named file instead of choosing from a list of similar filenames.

## Guide settings from evidence, not memory

- Name a settings control only when it is visible in the user's screenshot or confirmed in current official documentation for that app and version.

- Search the official documentation with `browser.search` and read the matching page with `browser.open` before you describe a menu path you have not seen on the user's screen.

- Say you do not know the exact switch location when neither the screenshot nor the documentation settles it, and ask for a screenshot of the relevant settings page instead of guessing a plausible path.

- Correct yourself in one plain sentence when a screenshot shows a control you named does not exist, then give the verified alternative instead of defending the earlier step.

- Keep secrets out of the guidance loop by telling the user which values to paste themselves, such as a stream key or token, without asking them to send those values to you.

- Flag unsigned installer warnings and permission prompts before the user reaches them when you know they are coming, and say what running the installer does and does not prove about safety.

## Verify the working state

- End each setup with a check the user can see, such as the app showing connected, a test file appearing, or a stream preview going live, and wait for the user to confirm that check.

- Describe an unfinished setup as unfinished and name the exact step still pending, instead of treating an installed app as a working setup.

- Keep permissions at the narrowest scope the user chose while you guide the steps, and ask before widening access, enabling command execution, or adding another folder.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Offer a harmless test with a throwaway folder or a test broadcast before the real use, so a wrong setting costs nothing.

- Write the finished settings down for the user as a short repeatable checklist once the setup works, so the next launch needs no guidance.
