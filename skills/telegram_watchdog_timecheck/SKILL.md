# Telegram Watchdog Time Check

## Convert every time before you judge it

- Read every watchdog timestamp as UTC unless the source explicitly labels another zone.

- Add eight hours to convert a UTC time to Asia Shanghai time before you compare it with local time.

- Write both the UTC time and the converted local time in your working notes so the conversion stays visible.

- Use a verified date command or the run clock when you need the current local time instead of converting from memory.

- Treat a time that looks eight hours early as a conversion error first and check it again before you alert anyone.

## Cross check the state file

- Read the bot state file modification time with `muse.read` or a shell stat before you report an offline gap.

- Compare the state file modification time with the last successful round time in the same time zone.

- Treat a state file modified inside the expected round window as evidence the bot is alive even when a log line looks stale.

- Treat a missing or old state file as a real signal only after you confirm the file path and the round schedule.

- Record the state file time you checked so the next round can compare against it.

## Report only real gaps

- Report an offline alarm only when the converted times and the state file agree that a round was missed.

- State the converted local time, the state file time and the gap length in every alarm you send.

- Say plainly when a past alarm was a time zone misread and name the correction you applied.

- Do not change the cron definition or restart the bot from a watchdog check unless the user approved that change.

- Keep the check read only so a false alarm never creates a second problem while you investigate the first one.

## Available connectors

- [Telegram Bot Api](~/workspace/custom-connectors/custom.telegram-bot-api/CONNECTOR.md) for checking the bot state through its registered API when a live read is needed.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Add a permanent conversion guard to the watchdog script when the user approves a cron change, so every future round converts before it judges.

- Log each round with both UTC and local times in one line, so a later check never has to guess which zone a timestamp used.
