# Desktop Release Smoke Gate

## Prove the core mode before the skin

- Name the one core action the user will try first, such as typing Chinese on the 9-key layout, mixing one clip, or issuing one card, and run that action yourself before polishing theme, buttons, or packaging.

- Run the core action on the awkward inputs too, such as an image with no audio track, an empty selection, and a custom count typed by hand, because the happy path hides the branches that crash.

- Stop and say the core mode does not work yet when it does not, instead of shipping a themed build that claims the mode in its version note.

- Give added features their own screen or panel when they arrive, and check at the real window size that no button stretches across the frame, nothing overlaps, and spacing stays readable.

## Smoke test startup, not just syntax

- Import every entry module the packaged app imports, in the same order the app imports them, because a compile check passes code that dies on import, such as a class inheriting itself after a bulk rename.

- Construct the main window headlessly or offscreen when the toolkit allows it, and treat a window that never constructs as a failed release even when every file compiles.

- Grep the definition lines after any bulk rename of a base class or component, and confirm no definition line was renamed into itself or into a name that does not exist yet.

- Install a crash hook before the other imports when the app runs without a console, writing the traceback to a log beside the program and showing the error tail, so a flash and close becomes a readable report instead of a mystery.

- Check the packaged file list against the source file list, so a new module, asset, or entry script is inside the installer and not only in the repository.

## Run install and update as one loop

- Test a fresh install to the default path and to a non-system drive path when the user installs there, and open the installed copy rather than the source copy.

- Test upgrading the previous installed version in place, and confirm the old version closes, the new version opens by itself when the update is automatic, the desktop shortcut points at the new copy, and no install popup repeats on every launch.

- Preserve license, account, and user state files across the upgrade, and remove or replace stale program files so an old interface cannot survive inside a new version number.

- Follow the latest instruction on automatic installation exactly, since the user may ask for progress full then auto install one day and cancel auto install the next, and restate which behaviour this build carries.

- Publish the package first and confirm its download address answers before pointing any version or update file at it, and bump the version on every interface change so an update check can see the new build.

## Check every license state

- Test each entitlement state the user can land in, at minimum valid, expired, banned or revoked, and not yet activated, with the real tier, remaining time, and expiry shown from the server response rather than hardcoded text.

- Lock every feature behind an expired or revoked license except renew, update, and exit, and verify the lock by trying a core action while expired instead of trusting the banner.

- Keep card issuing and other server calls off the interface thread, and confirm a slow or unreachable server shows a clear error and a retry path instead of freezing the window.

- Remember a device once it has authenticated when the user asks for that, and ask again only on a new device or after a credential change.

## Hold the release gate the user set

- Fix, verify, and report ready without publishing when the user says wait, hold, or do not release yet, and publish only when she says release or the original request itself asked for the release, even when the build is already finished.

- Send a short progress note at each stage change while a build or packaging run is long, naming the stage and what you are waiting for, so the user never has to ask whether it is done.

- Report what you ran yourself, naming the core action, the startup smoke, the install and update loop, and the license states, and name plainly what still needs a tap on her own machine.

- Send the fix as a manual download the user can install over the broken copy when that copy cannot open far enough to update itself.

## Available connectors

- [GitHub](/opt/hatch/connectors/github/CONNECTOR.md) for checking release assets and workflow runs before pointing an update file at a package.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Keep a tiny synthetic fixture for the core action, such as one image, one short clip, and one test card, so every release runs the same smoke in minutes.

- Pair this gate with `named_scope_only_editing` for scope width and `android_compose_prepush` when the same product also ships an Android package.
