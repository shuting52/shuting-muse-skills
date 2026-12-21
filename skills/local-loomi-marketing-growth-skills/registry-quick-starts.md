# Marketing Tool Quick Starts by Use Case

Detail file for [tools/REGISTRY.md](tools/REGISTRY.md): which guides to read first for common jobs, and the full sales-outbound tool chain with the rules that apply to every run.

## Setting up analytics tracking
1. Read [ga4.md](tools/integrations/ga4.md) for web analytics
2. Read [segment.md](tools/integrations/segment.md) if routing to multiple tools

## Launching a referral program
1. Read [rewardful.md](tools/integrations/rewardful.md) or [tolt.md](tools/integrations/tolt.md) for Stripe-based programs
2. Read [dub-co.md](tools/integrations/dub-co.md) for link tracking

## Setting up email automation
1. Read [customer-io.md](tools/integrations/customer-io.md) for behavior-based automation
2. Read [resend.md](tools/integrations/resend.md) for transactional email

## Running sales outbound (list → signals → enrich → verify → send → LinkedIn → CRM)

Strategy, copy, cadence, and compliance live in the `prospecting` and `cold-email` skills; this is the tool chain. Pick one tool per job; alternatives are listed so no single vendor is required.

| Step | Job | Tools (alternatives) | Claude Code (CLI/API) | Hosted agent (MCP) |
|------|-----|----------------------|:---------------------:|:------------------:|
| 1 | Build the account list | [apollo](tools/integrations/apollo.md), [zoominfo](tools/integrations/zoominfo.md), [clay](tools/integrations/clay.md), [exa](tools/integrations/exa.md) (lookalikes), [leadmagic](tools/integrations/leadmagic.md) (lookalikes), [apify](tools/integrations/apify.md) (public directories) | ✓ | ✓ |
| 2 | Add buying signals | [theirstack](tools/integrations/theirstack.md) (hiring, tech), [leadmagic](tools/integrations/leadmagic.md) (job changes), [rb2b](tools/integrations/rb2b.md) (site visitors), [github](tools/integrations/github.md) (dev intent) | ✓ | ✓ (rb2b via Zapier) |
| 3 | Find contacts and emails | [apollo](tools/integrations/apollo.md), [fullenrich](tools/integrations/fullenrich.md) (waterfall), [leadmagic](tools/integrations/leadmagic.md), [hunter](tools/integrations/hunter.md), [clay](tools/integrations/clay.md) | ✓ | ✓ |
| 4 | Verify before sending | [truelist](tools/integrations/truelist.md) (catch-all resolution), [precleared](tools/integrations/precleared.md) (whether the email is allowed in the recipient's country) | ✓ | ✓ |
| 5 | Send email sequences | [instantly](tools/integrations/instantly.md), [lemlist](tools/integrations/lemlist.md), [outreach](tools/integrations/outreach.md) (enterprise) | ✓ | ✓ |
| 6 | LinkedIn steps | [heyreach](tools/integrations/heyreach.md), [lemlist](tools/integrations/lemlist.md) (email + LinkedIn) | API | ✓ |
| 7 | Book meetings | [calendly](tools/integrations/calendly.md), [savvycal](tools/integrations/savvycal.md) | ✓ | ✓ |
| 8 | Log in the CRM | [hubspot](tools/integrations/hubspot.md), [attio](tools/integrations/attio.md), [close](tools/integrations/close.md), [salesforce](tools/integrations/salesforce.md) | ✓ | ✓ (salesforce via [composio](tools/integrations/composio.md)) |
| 9 | Retarget target accounts | [linkedin-ads](tools/integrations/linkedin-ads.md) (Matched Audiences) | ✓ | via composio |

**Rules that apply to every run:**
- **Verify every list before it reaches a sender** (step 4), and re-verify anything older than 30–60 days. Keep hard bounces under 2%.
- **One suppression list across tools**: customers, open deals, opt-outs from any channel, and past bounces, synced to every sender's blocklist.
- **A reply on any channel stops every channel** (email, LinkedIn, calls) for that person.
- **No LinkedIn scraping** with logged-in accounts, cookies, or fake profiles, and no Google Maps scrapers.
- **Hosted MCPs mostly sign in with per-user OAuth**, which suits interactive sessions with a human approving writes. Scheduled or unattended runs (a nightly signal sweep, reply triage) should use API keys through the CLIs or APIs, or MCPs that accept a key header (Instantly, Apollo, lemlist, Hunter, TheirStack, Firecrawl).
- **Stage outward-facing actions for approval** until the workflow has a track record: new campaigns, first sends to a segment, and CRM writes.

## Running email outreach for backlinks
1. Read [hunter.md](tools/integrations/hunter.md) for finding emails
2. Read [lemlist.md](tools/integrations/lemlist.md) or [instantly.md](tools/integrations/instantly.md) for sending campaigns

## Running paid ads
1. Read [google-ads.md](tools/integrations/google-ads.md) for search campaigns
2. Read [meta-ads.md](tools/integrations/meta-ads.md) for social campaigns
