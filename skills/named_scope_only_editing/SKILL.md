# Named Scope Only Editing

## Name the surface before you touch anything

- Name the surface the request targets in one line before you edit anything, and ask the user only when more than one surface could fit.

- Treat the boli App and the 淑婷试衣间 App as different surfaces, and treat the website and a Space as different surfaces again.

- Ask which App the user means when she says App and the conversation does not settle it.

- Never apply an App change to the website, and never apply a website change to an App, even when the same component name exists on both.

- Treat a pasted link or screenshot as a reference for the named surface only, and do not carry its contents into another surface.

- Treat material sent inside a product chat, such as a source document, library, or effect pack with a short can you do this, as material to apply to that product and its target app by default, and state that target in your first reply.

- Build a separate standalone or demo product from such material only when the user says new, separate, or demo, and never let assembling the material itself replace applying it where she already works.

## Read the width of the named scope

- Treat a screenshot plus one line of change as a change to the whole named surface, and sweep every page, title, link, button, label, and shadow on that surface before you report it done.

- Treat words that mean all, global, move over, or the whole project as an inventory job on the named surface, not as the few items visible in the screenshot.

- Restate a spatial instruction in plain geometry before you build it, such as swapping two blocks versus making one sticky, and check the result against that restatement.

- Keep the width inside the named surface, so a whole-surface sweep never becomes permission to change another App, the website, or a Space.

## List the named places and check the diff against them

- Write the named scope as a short list of files, screens, or versions before you start editing, and write the whole named surface as the scope when the request is wide.

- Touch only the items on that list while you work, and stop when a step would reach past the list.

- Review every changed file before you build or publish, and revert any change that is not on the list.

- Ask the user before you keep a change outside the named surface that looks useful, and leave it out when the user does not approve it. Features and sibling fixes inside the named surface that complete the request are part of the named scope, not an expansion of it.

- Treat a fix you notice on another surface as a separate request, and report it without applying it.

## Inventory the whole source against what ships

- List every menu, panel, preset, option, and entry in the source project or the old location before you claim a merge or a move is complete.

- Mark each listed item as shipped and visible, shipped but hidden, or not shipped, and give the reason for anything not shipped.

- Surface shipped features in the default view the user opens first, because a feature behind a mode the user does not open counts as not done.

- Sweep the old location after a move and remove or account for every leftover entry, then check the new location loads its real content and not only a placeholder.

## Build past the picture and sweep sibling surfaces

- Treat a screenshot replica as the floor, not the ceiling, and inventory every control, state, and workflow the picture implies before you build.

- Add real working features around that core workflow in the first delivery, such as presets, per area switches, a live preview of each state, import and export of the user settings, and a self check, instead of waiting for the user to ask why there are no features.

- Sweep every sibling surface the user can reach before delivery, including secondary panels, modes, orientations, light and dark variants, and pressed or long press states, and render or open each one yourself instead of asking her to screenshot them one by one.

- When you reskin or repackage an existing bundle, preserve the original format of each asset class, such as image encoding, dimensions, slicing, line endings, and version fields, and change an encoding only after proving the host app accepts it, because a package that previews can still fail when enabled.

- Check generic assets that stretch to fill a panel and text the host fills in itself, since those carry no visible label in the source and are the ones a main screen check misses.

- After any defect the user finds on one surface, sweep all sibling surfaces yourself before the next delivery and fix what you find there in the same pass.

## Verify from the user entry point before you say done

- Open the result the way the user will, on a phone sized screen when the user will use a phone, and check overlap, contrast, readability, and leftover entries there.

- Run the exact loop the user will use end to end, such as installing to the default path she named, updating an old version inside the app, selecting items and deleting the selection, and downloading through the channel she named.

- Treat code written, a build passing, or a deployment succeeding as progress only, and never as proof that the loop works from the user side.

- Connect an update system to the old version before you rely on it, and confirm the old version actually receives the new one instead of handing over packages one by one.

- Show flawed work with the shortfall named, and state what you verified yourself and what still needs a tap on her own device.

## Ship one named request per build

- Ship one named request per version and name it in the version note, and ship a wide request complete in that version rather than claiming a partial sweep done.

- Keep the diagnostic means from `android_crash_diagnosis` when a crash has no stack, and keep the prepush checks from `android_compose_prepush` for the build itself.

## Report only the named change

- Report the surface, the named places, and the version that carries the change.

- Name the places you deliberately left untouched when the user might expect them to change.

- Say that an unnamed change was reverted when you reverted one, and do not present it as part of the delivery.

## Available connectors

- [GitHub](/opt/hatch/connectors/github/CONNECTOR.md) for reviewing the diff of a change in a repository before you push it.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Split a request that names several surfaces into one build per surface, so a mistake on one surface never ships with the others.

- Keep the previous version and its rollback path ready before you publish a theme or surface change, because approval can reverse within minutes.
