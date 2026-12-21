# Android Crash Diagnosis

## Classify the crash before you touch code

- Read the crash log first and record whether it holds a Java stack or shows no record at all.

- Treat a log with no record as evidence that the crash may sit in the native layer and do not treat a Java side guess as a confirmed cause.

- Ask the user for the exact tap that crashes, the app version code, the phone model and a copy of the crash log before you change any code.

- Count how many screens crash and name the shared path when every new screen crashes, because a crash on all new screens points at code they share rather than at one screen.

## Ship instrumentation first

- Ship a diagnostic build before you ship a claimed fix whenever you have no stack and no reproduction on your side.

- Label the build as diagnostic in the version note and in your report to the user and never call it a fixed version.

- Add a crash log the user can view and copy, plus on disk breadcrumbs for each screen opened and each data load started.

- Add a main thread watchdog that records one line when the main thread stalls for more than four seconds.

- Keep the instrumentation in place until the user retests the named screens and sends the log back.

## Change one shared path at a time

- Test one hypothesis per build and change only the code that hypothesis names.

- Name the hypothesis in the build note and state plainly whether it is proven or only suspected.

- Check a competing explanation before you settle on one cause, such as a screen with no online image crashing even when the suspect is an image loader.

- Ask the user to test the exact screens and actions you named and to send the crash log and breadcrumbs before you build again.

## Report what is verified and what is only suspected

- Report the verified facts first, then the suspected cause, then the next test that would settle it.

- State the actual output of the built app, such as its real resolution and frame rate, when it differs from the values in the prompt.

- Ship a clean release with the diagnostic means removed only after the user confirms the named screens no longer crash.

## Available connectors

- [GitHub](/opt/hatch/connectors/github/CONNECTOR.md) for code, issues and pull requests in a repository the app lives in.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user to reproduce the crash on video when the log is empty and the words alone do not pin down the tap.

- Split a large new feature into smaller releases when a crash arrives with several new screens at once, so the shared path stays small.

- Reuse the prepush checks in `android_compose_prepush` for the build itself, and keep this skill for the crash triage around it.
