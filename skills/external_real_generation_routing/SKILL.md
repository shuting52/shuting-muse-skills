# External Real Generation Routing

## Name the generation backend before you build

- Treat a request for a temporary website, an external site, or a site outside a space as a request about where generation runs, and settle that before you build any page.

- Treat words such as real generation, generate in the browser, or log in with Muse as a hard requirement, and never answer them by leading with a static page whose generate button only copies a prompt.

- Offer a copy prompt page only as one labelled downgrade the user can choose, and only after the routes that truly generate are on the table.

- Read `~/docs/spaces.md` and `~/docs/artifacts.md` before you state what a space or a published page can do, because only static artifacts publish to a public link and an interactive space with its backend and stored data does not travel with that link.

- Check the current Muse documentation for an official sign in authorization or an external generation API before you claim either exists or does not exist, and say which document you checked and when.

- Never build a page that asks for the user's Muse password or sign in code, and never present a home made login form as signing in with Muse, because a real authorization flow returns a grant from the provider and a form you built returns nothing.

## Investigate the example the user names

- Open the repository, site, or post the user points to before you repeat a limit, and read its own README, licence, and setup steps for how generation actually runs there.

- Classify the mechanism you find in plain words, such as a local program driving signed in account sessions, a paid third party generation API behind its own accounts, or a static page that hands the prompt back to the user.

- Quote the example's own risk wording when it warns about authorization or account closure, and state the size, platform, and account setup it needs before you offer to install or copy it.

- Correct your earlier claim in the same reply when the example shows a route you had not considered, and name what that route costs in money, setup, and account risk instead of defending the first answer.

## Present the real routes and let the user pick

- Present the in space route first when it already generates for real, and say plainly that it runs on the user's Muse account inside the space and has no public address of its own.

- Present an external site with a paid generation API as the route that truly generates outside the space, and verify the provider price, key requirement, region, and per generation cost at the provider's own pages before the user spends or signs up.

- Present local session automation only as a qualified route for the user's own use, state that it drives a signed in account rather than using an official authorization, and require the user's explicit choice plus a throwaway account they import themselves before any install or import step.

- Keep the user's main account out of session automation, account pools, and reverse engineered clients unless the user explicitly orders otherwise after hearing the closure risk in one plain sentence.

- Ask for one choice between the routes that remain, with the cost and risk of each in the same message, and stop building the downgrade the user has already rejected.

## Verify generation, not the shell

- Test the chosen route with one real generation and confirm the media returns into the page or node, because a canvas that opens, a login page that renders, and a button that copies text none of them prove generation works.

- Report separately what you tested, what you left untested to save quota or money, and what only the user's device or account can confirm.

- Keep keys and account credentials out of chat, files, and the page source, and take any key the route needs through the secure entry flow the connector or skill for that provider provides.

- Recheck the route when the provider documentation, price, or terms change, and label any route you have not run end to end as unverified rather than presenting it as working.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Build the external page around the same interface and data format as the space, so moving between the space route and the external route does not strand the user's work.

- Prototype the chosen backend behind one generate button before you rebuild the full interface, so a route that cannot return media fails cheaply.
