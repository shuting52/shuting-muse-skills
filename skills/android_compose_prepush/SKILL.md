# Android Compose Pre-Push Check

## Pin the build surface and check every symbol

- Read the version catalog, the Compose BOM, and the Gradle files before you edit any Kotlin file.

- Treat a first push that passes CI as the normal result, not a lucky result.

- Treat any API you remember from a newer release as unproven until the pinned version proves it exists.

- AGP 9.x traps (bitten 2026-10-28, Backdrop 2.0.1 migration): AGP 9.0 and later embeds Kotlin, so do not apply org.jetbrains.kotlin.android in the app module, because configuration fails outright. AGP 9.1.0 requires Gradle 9.3.1 minimum, not 9.1.0. A library AAR metadata can force compileSdk and AGP minimums (backdrop 2.0.1 plus Compose 1.12.0 forced compileSdk 37 plus AGP 9.1.0), so read the CI log checkReleaseAarMetadata and version-check errors before guessing.

- Search the project for every new symbol you plan to use and confirm its definition or its import exists in the project.

- Import each extension function before you call it, even when the name looks familiar.

- Do not use CoroutineScope isActive because that property does not exist on CoroutineScope.

- Do not use positionInParent or positionInRoot unless the pinned BOM provides them.

- Replace a missing coordinate API with layout constants calculated from the layout itself.

- Check free disk space before you verify a large APK and use the home disk when the temporary disk is small.

- Confirm a code replacement slice starts before it ends and its anchor is unique, because a first match anchor can land in the wrong place and move the edit.

## Check state that survives recomposition

- Wrap the current value with rememberUpdatedState before you pass it into a pointerInput block keyed on Unit, because that block runs once and otherwise keeps the first value.

- Drag a slider twice before you report it fixed, and check that the second drag starts from the released value instead of jumping back to the first value.

- Save a slider value only on release, after tap to jump, continuous drag, and snapping to the step size all work.

- Use one shared shape object for a glass layer and its clip, because a continuous curve and an ordinary arc with the same number produce different corners and the mismatch shows at the corners.

- Keep a background translucent where blur must show through, because an opaque white or black background covers the blur underneath it.

- Migrate a corrupted saved value only when it matches the exact corrupted set, and leave a value the user changed herself untouched.

## Sign and align the exact package you deliver

- Create the fixed release signing key before the first package she installs on her phone, keep it in the project signing store outside any public repository, and record its certificate SHA-256 with the project, because a throwaway debug signature on version one forces an uninstall and data loss when the fixed signature arrives.

- Prefer the Gradle signing configuration so the build output is already the final package, and treat any manual resigning or repacking as a brand new package that needs the full checks in this section.

- Align before you sign, in this order: run `zipalign -p -f 4` on the unsigned package, then sign the aligned package with `apksigner` using the signature schemes the minimum SDK needs, and never run a rewriting `zipalign` after signing because it breaks the v2 and v3 signatures.

- Verify the final exact bytes you will attach or publish, not the Gradle output they came from: run `apksigner verify --verbose --print-certs`, run `zipalign -c -v 4` as a check only, and read the package name, version name, version code, and minimum SDK back from that file.

- Read the alignment check output for `resources.arsc` and the native libraries, because a hand signed package with unaligned resources installs as an invalid package on her phone even when the original build output was fine.

- Compare the certificate with the version already on her phone before delivery, and compute the size and SHA-256 only after the final signing, then point any in-app update manifest at that final file and hash.

- Send the install and first use steps in the same message as the package, naming any uninstall and data loss a certificate change forces, the first permission or core action she will meet, so she never has to ask how to use a package she just received.

## Publish the release before you point at it

- Upload the APK to the release first and confirm the file exists in the release location before you touch the version file.

- Push the version file only after the cloud APK URL returns 200 for the exact new APK, because a version file pushed two minutes early produces a 404 for the new version.

- Retry a 502, 503, or 504 response or a timeout up to three times with a longer timeout, and never retry a 404 the same way because a 404 means the file is not there yet.

- Tell the user that the unknown app install permission is a one time Android permission, so jump to settings only after the download finishes and let the install resume automatically.

## Push one change at a time

- Fetch origin main and sync your checkout to it before you push, so you never push over a stale checkout.

- Push one version at a time and wait for its CI run to finish before you push the next version.

- Follow a CI log redirect to its storage address and fetch the log without carrying auth headers meant for the first address.

- Tell the user as soon as the push starts that CI is running, and name the version, the expected build time, and the step you are waiting for.

- Send one short progress note when CI is still running after five minutes, and name the elapsed time and the last CI status you checked.

- Send another progress note every ten minutes while CI is still running, and report the pass or fail result as soon as CI finishes.

- Say plainly when you cannot check CI status, and name the time of your next check instead of inventing progress.

## Fetch the built package in the same session

- Poll the CI run yourself at short intervals while it runs, and never rely on a completion notification arriving, because a missed notification has twice left a finished package unfetched until the next day.

- Fetch the built APK as soon as CI passes, in the same session that pushed it, and verify it before you report the version done.

- At the start of a session on an app with a build in flight, check for CI runs that finished but were never fetched before you start new work on that app.

- When a session must end before CI finishes, tell the user the run is still building, name the version and the run, and state that fetching and verifying the package is the first step next session.

- Never leave a CI-complete package for the user to ask about, and treat a user prompt asking where the package is as a delivery failure to name plainly.

## Verify the release four ways

- Read the cloud version code and confirm it matches the new release.

- Read the cloud version name and confirm it matches the new release.

- Confirm the APK file exists in the release location for that version.

- Confirm the cloud APK URL points to that exact APK file.

- Check the APK contents for the new symbols and for the absence of the removed symbols.

- Name the mismatch when any fact differs, and report the release only after all four facts match and the signing, alignment, and entry point checks in this file pass.

## Prove it opens and shows from her entry point

- Tap through every main tab and bottom navigation destination after adding any new visual element, especially a badge, slider, or dialog on a tab she opens daily, because a passing build and a published release do not prove the tab opens.

- Never nest a backdrop sampling glass element inside a glass card, and render a small badge as a plain translucent capsule with no background sampling, because nested sampling has crashed a main tab on first tap.

- Treat deployed silent content as invisible until proven visible, and verify the exact count she will see on that screen after accounting for subsets shown elsewhere, the new items pinned with their marker, and preview images loading instead of black boxes.

- Fetch silent content files in parallel with a timeout sized to the largest payload, retry a failed file, and refresh the open screen in place when the fetch lands, so she never has to force stop the app or exit and re-enter twice to prove an update arrived.

- Announce a silent update only after that visibility check, or say plainly that the data is deployed but not yet verified on her screen.

- Keep third party helper plumbing invisible by building the parser or backend in and auto recognising the clipboard or pasted URL, with no named helper buttons in the interface, unless she asked for that named site as its own entry.

- Read the third party service documentation itself and test the exact target site before presenting it as a download or parsing option, and check its supported site list, its terms for use by other projects, and whether the route is currently paused or rate limited, because a recommended route that no longer supports the target site wastes her choice.

## Available connectors

- [GitHub](/opt/hatch/connectors/github/CONNECTOR.md) for code, issues and pull requests in a repository the app lives in.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Bump the pinned BOM deliberately when a newer API is genuinely needed, and recheck every symbol after the bump.

- Split a large change into smaller pushes when the first push keeps failing for unrelated symbols.

- Keep a short list of APIs the pinned BOM lacks, and consult it before you write new Compose code.
