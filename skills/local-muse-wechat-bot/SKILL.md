# Muse WeChat Bot

## Bind the bot once

- Run the deployed bridge from its real files and never rewrite its protocol code from memory.

- Ask the user to scan the login code once and send one first message to open a session before you promise any reply.

- Treat a send failure before any first message as a missing session and ask the user to send one message first.

- Keep tokens and user identifiers out of chat text and out of long term memory text.

- Reply only to the binding user in private chat unless the user explicitly approves a wider audience.

## Keep the daemon alive

- Run the supervisor as a real file with a visible process name so a second start can recognise the first one.

- Check for exactly one supervisor after a start and remove any duplicate supervisors before you report the bridge as healthy.

- Use a short supervisor loop to restart a dead daemon and keep a one minute keepalive as a fallback for machine resets.

- Pause for one hour when the service reports a session pause and never poll hard through that pause.

- Check the daemon log for a crash stack or a normal stop before you name a cause for a silent exit.

## Answer in tiers

- Answer exact identity and greeting matches directly from the supervisor loop without starting a general agent.

- Answer fixed time date and weather queries directly from a verified source without starting a general agent.

- Cache a fixed weather result for one hour and reuse the cache for repeat queries in that hour.

- Use a verified coordinate table for weather cities and verify any new city before you add it.

- Leave an unmatched city a date beyond seven days or a failed source to the Hook tier instead of guessing an answer.

- Wake the general agent through the Hook tier only when a new unprocessed message exists and keep the one minute loop as a fallback.

- Mark a message as processed only after its reply has been sent and let later tiers skip messages that are already marked.

- Tell the user honestly that a general agent reply cannot promise five seconds because polling plus agent startup plus thinking already took about forty seconds in the observed case.

## Diagnose a delay without guessing

- Split a delay into daemon receipt time Hook wake time and agent reply time before you blame one layer.

- Treat a single proxy disconnect before a silent exit as a precursor and not as a proven cause.

- Check whether the cursor was saved after a successful poll because a saved cursor points to delay rather than loss.

- Verify a supervisor fix by killing the daemon once and confirming fast recovery with only one supervisor left.

- Report the measured seconds for a test message instead of repeating a target as if it were a result.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Add a new fixed query type only after it has a direct source and a fast test result.

- Keep the general agent tier for open questions even when fixed replies get faster.
