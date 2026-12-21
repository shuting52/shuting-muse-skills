# Face Swap Variant Discipline

## Keep a variant registry

- Record every live space or app that carries the same face swap or identity feature in one registry with its slug, its build id, its stored face source, the date that source was set and every fix it has received.

- Add a new entry the moment a second variant is created, even when the user asked for a fresh start that does not copy the old one.

- Retire a variant explicitly when the user stops using it and remove it from the registry so nobody tests a dead copy by mistake.

## Confirm the swap logic before you fix

- Confirm the settled logic for the variant you are fixing: the reference image is the canvas, its scene, pose, clothes, composition and background stay unchanged, only the face changes to the stored avatar face, and the description box only finishes the swap.

- Read the local face lock skill to find the current identity baseline before you check any variant, and treat a stored avatar set before that baseline was chosen as stale until you verify it.

- Ask the user which space they tested in before you diagnose a wrong face report, then check that exact variant and its face source instead of assuming the fix already landed there.

## Fix every live variant

- Apply each repair to every live variant in the registry, not only to the one the user just tested.

- Use the same repair in each variant: a face crop close up as an extra identity reference plus an itemized lock on the facial features plus a verify the face and redo step, with no beautifying retouch that changes the face.

- Update the registry entry for each variant as you fix it, and name any variant you deliberately left out with the reason the user gave.

## Verify and report honestly

- Check the fixed variant from its running build before you report it fixed, and state plainly when the sandbox did not run a full real swap generation so the user test is still the verdict.

- Report the fix per variant by slug, with the face source each one now uses, instead of reporting one fix as if it covered them all.

- Rework a variant again when its face still does not match, and ask again which variant the user tested before you change your diagnosis.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Offer to retire the extra variants and keep one canonical space when the user agrees, so later fixes have only one place to land.

- Offer to point every variant at one shared face source the user sets once, when the platform lets the variants share it.
