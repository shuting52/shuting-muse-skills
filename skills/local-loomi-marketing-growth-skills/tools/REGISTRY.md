# Marketing Tools Registry

Tool capabilities and integration methods for AI agents: 130 tools with category, API/MCP/CLI/SDK availability, and guide.

## How to Use This Registry

1. **Find tools** in the Tool Index below, or by job in [registry-by-category.md](../registry-by-category.md).
2. **Check integration methods** in the index's API, MCP, CLI, and SDK columns.
3. **Read the integration guide** in `integrations/` for setup and common operations.
4. **Connect accounts** via [guided setup](SETUP.md): local credentials, approval gates, first read-only check.

---

## Verified Partners

> **Full rules & boundaries:** [PARTNERS.md](PARTNERS.md) — the canonical governance doc (tool taxonomy, what sponsorship buys and never buys, disclosure, the partner lifecycle, and the `integrations/` spec).

◆ **Verified Partners** are tools whose makers fund Marketing Skills through the [partner program](https://marketing-skills.com/sponsorship). What the marker means — and doesn't:

- **Disclosed + vetted for fit.** Each carries a disclosure header in its integration guide and is marked ◆ in the index below.
- **Additive, never biasing.** A partner is listed *alongside* the neutral options for the same job, never instead of them. Partner status never removes or demotes another tool and **never changes what any skill recommends** — if a non-partner is the right answer, that's the answer. The badge means "paid, disclosed, vetted for fit," not "best in category."

Anyone — including tool makers and partners — may contribute content that names a tool, as long as it makes an agent *aware* of the right option without manufacturing a recommendation. The bar is the integrity rubric in `CONTRIBUTING.md` (options not one answer, disclosed, passes the swap test).

| Partner | Category | Guide |
|---------|----------|-------|
| ◆ Converly | Conversion tracking / attribution | [converly.md](integrations/converly.md) |
| ◆ Ploy | AI website & growth platform | [ploy.md](integrations/ploy.md) |
| ◆ AIsa | SEO, search & social data | [aisa.md](integrations/aisa.md) |
| ◆ Omnia | AI search visibility (AEO) | [omnia.md](integrations/omnia.md) |
| ◆ Livestorm | Webinars & virtual events | [livestorm.md](integrations/livestorm.md) |

---

## Tool Index

| Tool | Category | API | MCP | CLI | SDK | Guide |
|------|----------|:---:|:---:|:---:|:---:|-------|
| ◆ converly | Conversion Tracking | ✓ | ✓ | ✓ | ✓ | [converly.md](integrations/converly.md) |
| ◆ ploy | Website | ✓ | - | ✓ | - | [ploy.md](integrations/ploy.md) |
| ◆ aisa | SEO / Data APIs | ✓ | ✓ | ✓ | - | [aisa.md](integrations/aisa.md) |
| ga4 | Analytics | ✓ | ✓ | [✓](clis/ga4.js) | ✓ | [ga4.md](integrations/ga4.md) |
| mixpanel | Analytics | ✓ | ✓ | [✓](clis/mixpanel.js) | ✓ | [mixpanel.md](integrations/mixpanel.md) |
| amplitude | Analytics | ✓ | ✓ | [✓](clis/amplitude.js) | ✓ | [amplitude.md](integrations/amplitude.md) |
| posthog | Analytics | ✓ | ✓ | ✓ | ✓ | [posthog.md](integrations/posthog.md) |
| segment | Analytics | ✓ | - | [✓](clis/segment.js) | ✓ | [segment.md](integrations/segment.md) |
| adobe-analytics | Analytics | ✓ | - | [✓](clis/adobe-analytics.js) | ✓ | [adobe-analytics.md](integrations/adobe-analytics.md) |
| plausible | Analytics | ✓ | - | [✓](clis/plausible.js) | - | [plausible.md](integrations/plausible.md) |
| google-search-console | SEO | ✓ | - | [✓](clis/google-search-console.js) | ✓ | [google-search-console.md](integrations/google-search-console.md) |
| semrush | SEO | ✓ | ✓ | [✓](clis/semrush.js) | - | [semrush.md](integrations/semrush.md) |
| ahrefs | SEO | ✓ | ✓ | [✓](clis/ahrefs.js) | - | [ahrefs.md](integrations/ahrefs.md) |
| dataforseo | SEO | ✓ | - | [✓](clis/dataforseo.js) | ✓ | [dataforseo.md](integrations/dataforseo.md) |
| seomator | SEO | - | ✓ | ✓ | ✓ | [seomator.md](integrations/seomator.md) |
| app-store-connect-cli | App Store | - | - | ✓ | - | [app-store-connect-cli.md](integrations/app-store-connect-cli.md) |
| goanyapi | SEO / Data APIs | ✓ | ✓ | [✓](clis/goanyapi.js) | - | [goanyapi.md](integrations/goanyapi.md) |
| keywords-everywhere | SEO | ✓ | - | [✓](clis/keywords-everywhere.js) | - | [keywords-everywhere.md](integrations/keywords-everywhere.md) |
| rankparse | SEO | ✓ | ✓ | [✓](clis/rankparse.js) | - | [rankparse.md](integrations/rankparse.md) |
| ◆ omnia | AEO | ✓ | ✓ | - | - | [omnia.md](integrations/omnia.md) |
| cloro | AEO | ✓ | ✓ | [✓](clis/cloro.js) | - | [cloro.md](integrations/cloro.md) |
| clearbit | Data Enrichment (legacy) | ✓ | - | [✓](clis/clearbit.js) | ✓ | [clearbit.md](integrations/clearbit.md) |
| apollo | Data Enrichment | ✓ | ✓ | [✓](clis/apollo.js) | - | [apollo.md](integrations/apollo.md) |
| zoominfo | Data Enrichment | ✓ | ✓ | [✓](clis/zoominfo.js) | - | [zoominfo.md](integrations/zoominfo.md) |
| clay | Data Enrichment | ✓ | ✓ | [✓](clis/clay.js) | - | [clay.md](integrations/clay.md) |
| fullenrich | Data Enrichment | ✓ | ✓ | - | - | [fullenrich.md](integrations/fullenrich.md) |
| leadmagic | Data Enrichment | ✓ | ✓ | ✓ | - | [leadmagic.md](integrations/leadmagic.md) |
| rowbound | Data Enrichment | - | ✓ | ✓ | - | [rowbound.md](integrations/rowbound.md) |
| supermetrics | Data Aggregation | ✓ | ✓ | [✓](clis/supermetrics.js) | - | [supermetrics.md](integrations/supermetrics.md) |
| coupler | Data Aggregation | ✓ | ✓ | [✓](clis/coupler.js) | - | [coupler.md](integrations/coupler.md) |
| hubspot | CRM | ✓ | ✓ | ✓ | ✓ | [hubspot.md](integrations/hubspot.md) |
| salesforce | CRM | ✓ | ✓ | ✓ | ✓ | [salesforce.md](integrations/salesforce.md) |
| close | CRM | ✓ | ✓ | [✓](clis/close.js) | - | [close.md](integrations/close.md) |
| attio | CRM | ✓ | ✓ | - | ✓ | [attio.md](integrations/attio.md) |
| stripe | Payments | ✓ | ✓ | ✓ | ✓ | [stripe.md](integrations/stripe.md) |
| paddle | Payments | ✓ | - | [✓](clis/paddle.js) | ✓ | [paddle.md](integrations/paddle.md) |
| agentaos | Payments | ✓ | ✓ | ✓ | ✓ | [agentaos.md](integrations/agentaos.md) |
| rewardful | Referral | ✓ | - | [✓](clis/rewardful.js) | - | [rewardful.md](integrations/rewardful.md) |
| tolt | Referral | ✓ | ✓ | [✓](clis/tolt.js) | - | [tolt.md](integrations/tolt.md) |
| linkjolt | Referral | ✓ | ✓ | - | - | [linkjolt.md](integrations/linkjolt.md) |
| dub-co | Links | ✓ | - | [✓](clis/dub.js) | ✓ | [dub-co.md](integrations/dub-co.md) |
| mention-me | Referral | ✓ | - | [✓](clis/mention-me.js) | - | [mention-me.md](integrations/mention-me.md) |
| partnerstack | Affiliate | ✓ | ✓ | [✓](clis/partnerstack.js) | - | [partnerstack.md](integrations/partnerstack.md) |
| mailchimp | Email | ✓ | ✓ | [✓](clis/mailchimp.js) | ✓ | [mailchimp.md](integrations/mailchimp.md) |
| customer-io | Email | ✓ | ✓ | [✓](clis/customer-io.js) | ✓ | [customer-io.md](integrations/customer-io.md) |
| sendgrid | Email | ✓ | - | [✓](clis/sendgrid.js) | ✓ | [sendgrid.md](integrations/sendgrid.md) |
| resend | Email | ✓ | ✓ | [✓](clis/resend.js) | ✓ | [resend.md](integrations/resend.md) |
| sequenzy | Email | ✓ | ✓ | ✓ | - | [sequenzy.md](integrations/sequenzy.md) |
| nitrosend | Email | ✓ | ✓ | - | - | [nitrosend.md](integrations/nitrosend.md) |
| kit | Email | ✓ | ✓ | [✓](clis/kit.js) | ✓ | [kit.md](integrations/kit.md) |
| beehiiv | Newsletter | ✓ | ✓ | [✓](clis/beehiiv.js) | - | [beehiiv.md](integrations/beehiiv.md) |
| klaviyo | Email/SMS | ✓ | ✓ | [✓](clis/klaviyo.js) | ✓ | [klaviyo.md](integrations/klaviyo.md) |
| postmark | Email | ✓ | - | [✓](clis/postmark.js) | ✓ | [postmark.md](integrations/postmark.md) |
| brevo | Email/SMS | ✓ | ✓ | [✓](clis/brevo.js) | ✓ | [brevo.md](integrations/brevo.md) |
| activecampaign | Email/CRM | ✓ | ✓ | [✓](clis/activecampaign.js) | ✓ | [activecampaign.md](integrations/activecampaign.md) |
| twilio | SMS/Voice | ✓ | ✓ | ✓ | ✓ | [twilio.md](integrations/twilio.md) |
| plivo | SMS/Voice | ✓ | - | - | ✓ | [plivo.md](integrations/plivo.md) |
| postscript | SMS | ✓ | - | - | - | [postscript.md](integrations/postscript.md) |
| attentive | SMS | ✓ | ✓ | - | - | [attentive.md](integrations/attentive.md) |
| audiencetap | SMS/Email | ✓ | - | - | - | [audiencetap.md](integrations/audiencetap.md) |
| hunter | Email Outreach | ✓ | ✓ | [✓](clis/hunter.js) | - | [hunter.md](integrations/hunter.md) |
| snov | Email Outreach | ✓ | - | [✓](clis/snov.js) | - | [snov.md](integrations/snov.md) |
| truelist (house tool) | Email Verification | ✓ | ✓ | [✓](clis/truelist.js) | ✓ | [truelist.md](integrations/truelist.md) |
| hyper-elements | Email Testing | - | - | ✓ | ✓ | [hyper-elements.md](integrations/hyper-elements.md) |
| precleared | Email Compliance | ✓ | ✓ | - | ✓ | [precleared.md](integrations/precleared.md) |
| github | Developer Intent | ✓ | - | [✓](clis/github-prospects.js) | ✓ | [github.md](integrations/github.md) |
| firecrawl | Site Scraping & AI Search | ✓ | ✓ | [✓](clis/firecrawl.js) | ✓ | [firecrawl.md](integrations/firecrawl.md) |
| browserbase | Site Scraping | ✓ | ✓ | - | ✓ | [browserbase.md](integrations/browserbase.md) |
| apify | Site Scraping | ✓ | ✓ | ✓ | ✓ | [apify.md](integrations/apify.md) |
| lemlist | Email Outreach | ✓ | ✓ | [✓](clis/lemlist.js) | - | [lemlist.md](integrations/lemlist.md) |
| instantly | Email Outreach | ✓ | ✓ | [✓](clis/instantly.js) | - | [instantly.md](integrations/instantly.md) |
| google-ads | Ads | ✓ | ✓ | [✓](clis/google-ads.js) | ✓ | [google-ads.md](integrations/google-ads.md) |
| meta-ads | Ads | ✓ | ✓ | [✓](clis/meta-ads.js) | ✓ | [meta-ads.md](integrations/meta-ads.md) |
| linkedin-ads | Ads | ✓ | - | [✓](clis/linkedin-ads.js) | - | [linkedin-ads.md](integrations/linkedin-ads.md) |
| tiktok-ads | Ads | ✓ | - | [✓](clis/tiktok-ads.js) | ✓ | [tiktok-ads.md](integrations/tiktok-ads.md) |
| zapier | Automation | ✓ | ✓ | [✓](clis/zapier.js) | ✓ | [zapier.md](integrations/zapier.md) |
| hotjar | CRO | ✓ | - | [✓](clis/hotjar.js) | - | [hotjar.md](integrations/hotjar.md) |
| optimizely | A/B Testing | ✓ | ✓ | [✓](clis/optimizely.js) | ✓ | [optimizely.md](integrations/optimizely.md) |
| calendly | Scheduling | ✓ | ✓ | [✓](clis/calendly.js) | - | [calendly.md](integrations/calendly.md) |
| savvycal | Scheduling | ✓ | ✓ | [✓](clis/savvycal.js) | - | [savvycal.md](integrations/savvycal.md) |
| typeform | Forms | ✓ | ✓ | [✓](clis/typeform.js) | ✓ | [typeform.md](integrations/typeform.md) |
| intercom | Messaging | ✓ | - | [✓](clis/intercom.js) | ✓ | [intercom.md](integrations/intercom.md) |
| outreach | Sales Engagement | ✓ | ✓ | [✓](clis/outreach.js) | - | [outreach.md](integrations/outreach.md) |
| heyreach | LinkedIn Outreach | ✓ | ✓ | ✓ | - | [heyreach.md](integrations/heyreach.md) |
| crossbeam | Partner Ecosystem | ✓ | ✓ | [✓](clis/crossbeam.js) | - | [crossbeam.md](integrations/crossbeam.md) |
| introw | Partner Ecosystem | - | ✓ | - | - | [introw.md](integrations/introw.md) |
| pendo | Product Analytics | ✓ | - | [✓](clis/pendo.js) | - | [pendo.md](integrations/pendo.md) |
| similarweb | Competitive Intelligence | ✓ | ✓ | [✓](clis/similarweb.js) | - | [similarweb.md](integrations/similarweb.md) |
| scrapecreators | Competitive Intelligence | ✓ | ✓ | ✓ | - | [scrapecreators.md](integrations/scrapecreators.md) |
| adspy | Competitive Intelligence | ✓ | ✓ | - | - | [adspy.md](integrations/adspy.md) |
| getyoutubetranscript | Competitive Intelligence | ✓ | ✓ | ✓ | - | [getyoutubetranscript.md](integrations/getyoutubetranscript.md) |
| scrapewhale | Competitive Intelligence | ✓ | ✓ | - | - | [scrapewhale.md](integrations/scrapewhale.md) |
| signalshelf | Competitive Intelligence | ✓ | ✓ | - | - | [signalshelf.md](integrations/signalshelf.md) |
| parallel | AI Search | ✓ | ✓ | [✓](clis/parallel.js) | ✓ | [parallel.md](integrations/parallel.md) |
| exa | AI Search | ✓ | ✓ | [✓](clis/exa.js) | ✓ | [exa.md](integrations/exa.md) |
| firehose | Competitive Intelligence | ✓ | - | - | - | [firehose.md](integrations/firehose.md) |
| calven | Competitive Intelligence | - | ✓ | - | - | [calven.md](integrations/calven.md) |
| sparktoro | Audience Research | - | - | - | - | [sparktoro.md](integrations/sparktoro.md) |
| adlicio | Audience Research | ✓ | ✓ | ✓ | - | [adlicio.md](integrations/adlicio.md) |
| rb2b | Visitor Identification | ✓ | - | - | - | [rb2b.md](integrations/rb2b.md) |
| theirstack | Hiring & Tech Signals | ✓ | ✓ | - | - | [theirstack.md](integrations/theirstack.md) |
| gong | Revenue Intelligence | ✓ | - | - | - | [gong.md](integrations/gong.md) |
| airops | AI Content | ✓ | - | [✓](clis/airops.js) | - | [airops.md](integrations/airops.md) |
| admakeai | AI Content | ✓ | ✓ | - | - | [admakeai.md](integrations/admakeai.md) |
| hermoso | AI Content | ✓ | ✓ | ✓ | - | [hermoso.md](integrations/hermoso.md) |
| marcora | AI Content | ✓ | ✓ | - | - | [marcora.md](integrations/marcora.md) |
| buffer | Social | ✓ | ✓ | [✓](clis/buffer.js) | - | [buffer.md](integrations/buffer.md) |
| post-bridge | Social | ✓ | ✓ | ✓ | - | [post-bridge.md](integrations/post-bridge.md) |
| postonce | Social | ✓ | ✓ | - | - | [postonce.md](integrations/postonce.md) |
| adeli | Social | ✓ | ✓ | - | ✓ | [adeli.md](integrations/adeli.md) |
| socialtoai | Social Data | ✓ | ✓ | - | - | [socialtoai.md](integrations/socialtoai.md) |
| wistia | Video | ✓ | - | [✓](clis/wistia.js) | - | [wistia.md](integrations/wistia.md) |
| heygen | Video | ✓ | ✓ | - | ✓ | [heygen.md](integrations/heygen.md) |
| hyperframes | Video | - | - | ✓ | ✓ | [hyperframes.md](integrations/hyperframes.md) |
| trustpilot | Reviews | ✓ | - | [✓](clis/trustpilot.js) | - | [trustpilot.md](integrations/trustpilot.md) |
| g2 | Reviews | ✓ | - | [✓](clis/g2.js) | - | [g2.md](integrations/g2.md) |
| onesignal | Push | ✓ | - | [✓](clis/onesignal.js) | ✓ | [onesignal.md](integrations/onesignal.md) |
| demio | Webinar | ✓ | - | [✓](clis/demio.js) | - | [demio.md](integrations/demio.md) |
| ◆ livestorm | Webinar | ✓ | ✓ | [✓](clis/livestorm.js) | - | [livestorm.md](integrations/livestorm.md) |
| agent-press-wire | Press Release Distribution | ✓ | ✓ | - | - | [agent-press-wire.md](integrations/agent-press-wire.md) |
| shopify | Commerce | ✓ | - | ✓ | ✓ | [shopify.md](integrations/shopify.md) |
| wordpress | CMS | ✓ | - | ✓ | ✓ | [wordpress.md](integrations/wordpress.md) |
| webflow | CMS | ✓ | ✓ | ✓ | ✓ | [webflow.md](integrations/webflow.md) |
| sanity | Headless CMS | ✓ | - | ✓ | ✓ | [sanity.md](integrations/sanity.md) |
| contentful | Headless CMS | ✓ | - | ✓ | ✓ | [contentful.md](integrations/contentful.md) |
| strapi | Headless CMS | ✓ | - | ✓ | ✓ | [strapi.md](integrations/strapi.md) |
| composio | Integration Layer | ✓ | ✓ | ✓ | ✓ | [composio.md](integrations/composio.md) |
| magister (house tool) | Integration Layer / Marketing Platform | ✓ | ✓ | - | - | [magister.md](integrations/magister.md) |
| cogny | Integration Layer | - | ✓ | - | - | [cogny.md](integrations/cogny.md) |
| glasser | Integration Layer | ✓ | ✓ | ✓ | - | [glasser.md](integrations/glasser.md) |

CLI column: a linked ✓ is this repository's CLI in `clis/` (69 tools without their own; see below); a plain ✓ is the vendor's own. "(house tool)" tools — truelist, magister — are built by this repository's maintainer; say so if you name one.

---

## By Category

What each tool fits, its notes, and how to choose within a category — 42 categories from Analytics and SEO to AEO, Competitive Intelligence, and Commerce & CMS — are in [registry-by-category.md](../registry-by-category.md).

### Reviews

**trustpilot** for consumer reviews, **g2** for B2B software; invitation, triage, and testimonial-reuse rules are with the full notes in [registry-by-category.md](../registry-by-category.md).

---

## CLI Tools

Zero-dependency, single-file Node.js CLIs for tools that don't ship their own. See [`clis/README.md`](clis/README.md) for install instructions and usage.

All CLIs follow a consistent pattern:
- **No dependencies** — Node 18+ only, uses native `fetch`
- **JSON output** — pipe to `jq`, save to file, or use in scripts
- **Env var auth** — set `{TOOL}_API_KEY` and go
- **Consistent commands** — `{tool} <resource> <action> [options]`

---

## MCP-Enabled Tools

The index's MCP column is the list: 88 of 130 tools have an MCP server. Configure it before use. Most hosted servers use per-user OAuth (interactive sessions); for scheduled or unattended runs use an API key via CLI/API or a key-header MCP. Not in the index: attio's MCP writes need confirmation; rowbound and seomator are local stdio servers.

Five gateways front many tools or providers at once (setup and pricing in [registry-mcp-and-gateways.md](../registry-mcp-and-gateways.md)):

- **composio** — managed OAuth, pre-built connectors for 500+ tools via one MCP server; for OAuth-heavy tools without native servers. Prefer native MCP servers when available (deeper coverage).
- **◆ aisa** — SEO, search, social, and company-data providers through one account, per-call pricing; compare against direct connections or manual exports.
- **cogny** — marketing channels only (Search Console, Semrush, LinkedIn/Reddit/TikTok Ads, Plausible, …) behind one MCP URL with managed OAuth; from $9/mo.
- **magister** (house tool; say so if you name it) — one MCP server fronting a brand's connected ad, analytics, CMS, email, social, and CRM accounts, plus visibility/audit/keyword API; 300 free credits once, from $29/mo (checked 2026-11-19). Campaigns are created paused, can't be activated over MCP; publishing/sending ask for confirmation.
- **glasser** — pay-per-call broker for paid data APIs under one key, no subscription; data APIs only, no OAuth tools.

---

## Quick Start by Use Case

Full chains, including the 9-step sales-outbound table, are in [registry-quick-starts.md](../registry-quick-starts.md). First guides: analytics [ga4.md](integrations/ga4.md) (+ [segment.md](integrations/segment.md) to route to multiple tools); referral [rewardful.md](integrations/rewardful.md) / [tolt.md](integrations/tolt.md), links [dub-co.md](integrations/dub-co.md); email [customer-io.md](integrations/customer-io.md) (behavior) and [resend.md](integrations/resend.md) (transactional); backlinks [hunter.md](integrations/hunter.md) to find, [lemlist.md](integrations/lemlist.md) / [instantly.md](integrations/instantly.md) to send; ads [google-ads.md](integrations/google-ads.md), [meta-ads.md](integrations/meta-ads.md).

Sales outbound: list → signals → enrich → verify → send → LinkedIn → CRM (strategy/copy/cadence/compliance in the `prospecting` and `cold-email` skills). Every run:

- **Verify every list before it reaches a sender**, and re-verify anything older than 30–60 days. Keep hard bounces under 2%.
- **One suppression list across tools**: customers, open deals, opt-outs from any channel, and past bounces, synced to every sender's blocklist.
- **A reply on any channel stops every channel** (email, LinkedIn, calls) for that person.
- **No LinkedIn scraping** with logged-in accounts, cookies, or fake profiles, and no Google Maps scrapers.
- **Stage outward-facing actions for approval** until the workflow has a track record: new campaigns, first sends to a segment, and CRM writes.

---

## Detail Files

- `../registry-by-category.md` — 42 category sections: fits, notes (pricing models, limits, traps), and choosing rules. Open with `muse.read` when picking between tools or before recommending one.
- `../registry-mcp-and-gateways.md` — Composio, AIsa, Cogny, Magister, Glasser in full: setup, channels/providers, pricing, guardrails. Open with `muse.read` when connecting several accounts or providers through one gateway.
- `../registry-quick-starts.md` — quick starts plus the full 9-step sales-outbound chain and rules. Open with `muse.read` when planning an outbound run or starting one of those jobs.
