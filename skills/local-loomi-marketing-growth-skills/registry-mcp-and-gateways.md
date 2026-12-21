# MCP Gateways and Integration Layers

Detail file for [tools/REGISTRY.md](tools/REGISTRY.md). Whether a tool has an MCP server is in the registry Tool Index's MCP column (88 of 130 tools), and MCP auth for interactive versus unattended runs is covered there; this file covers the five gateways that front many tools or data providers at once.

## Composio Integration

[Composio](tools/integrations/composio.md) provides managed OAuth and pre-built connectors for 500+ tools via a single MCP server. It adds MCP access to tools that don't have native MCP servers, including Salesforce, LinkedIn Ads, Google Sheets, Slack, Notion, and more. (HubSpot and Meta Ads now have their own official MCP servers.)

- **Setup**: `npx @composio/mcp@latest setup`
- **Quick start**: See [tools/composio/README.md](tools/composio/README.md)
- **Marketing tool mapping**: See [tools/composio/marketing-tools.md](tools/composio/marketing-tools.md)

Use Composio when you need MCP access to OAuth-heavy tools. Prefer native MCP servers (GA4, Stripe, Mailchimp, etc.) when available — they have deeper coverage.

## AIsa Data Access

[◆ AIsa](tools/integrations/aisa.md) offers access to supported SEO, search, social, and company-data providers through one account. Check operation coverage, account access, and pricing before choosing it alongside direct provider connections or manual exports. Its data access serves a different need from connecting existing SaaS accounts through Composio.

- **Quick start**: [tools/aisa/README.md](tools/aisa/README.md)
- **Coverage and alternatives**: [tools/aisa/coverage-map.md](tools/aisa/coverage-map.md)
- **Evaluation scenarios**: [tools/aisa/evals/README.md](tools/aisa/evals/README.md)

## Cogny Integration

[Cogny](tools/integrations/cogny.md) is a hosted MCP gateway focused on marketing channels — one federated MCP URL with managed OAuth across every channel you've connected. Narrower than Composio (marketing-only) and useful when you want SEO, paid social, and privacy-friendly analytics behind a single MCP login.

- **Setup**: connect channels at [cogny.com](https://cogny.com), then in Claude.ai go to Settings → Connectors → Add custom connector and paste `https://app.cogny.com/mcp`
- **Channels**: Search Console, Bing Webmaster, Semrush, LinkedIn Ads, Reddit Ads, TikTok Ads, Plausible, Fathom
- **Pricing**: Solo plan starts at $9/mo (7-day trial)

Use Cogny when you only need marketing channels and want to avoid running your own OAuth proxy. Prefer native APIs when you need deep, custom control of a single tool.

## Magister Integration

[Magister](tools/integrations/magister.md) is a marketing platform with one MCP server in front of a brand's connected accounts: ad platforms, GA4, Search Console, CMS, email, social, and CRM. A separate API runs AI visibility checks, site audits, and keyword research. **House tool: Magister is built by this repository's maintainer.** It is listed next to the other options here, not ahead of them; say who builds it if you name it.

- **Setup**: `claude mcp add --transport http --scope user magister https://mcp.magistermarketing.com/mcp`, then sign in with OAuth
- **Guardrails**: ad campaigns are created paused and can't be activated over MCP; publishing and sending ask for confirmation
- **Pricing**: 300 free credits once; plans from $29 a month with metered credits (checked 2026-11-19)

Use Magister when one connection to several marketing accounts, with marketing jobs built in, suits the work. Prefer Composio or Cogny for connectors alone, Supermetrics or Coupler for pipelines into sheets and BI tools, and a platform's own API or MCP server for deep control of one tool.

## Glasser Integration

[Glasser](tools/integrations/glasser.md) is a pay-per-call broker for paid data APIs — SEO metrics, SERP, web/news search, company and person enrichment, email finding, social scraping — under one key. Data APIs only; OAuth tools (GA4, ad platforms, CRMs) are not covered.

- **Setup**: `npm install -g @glasser-ai/cli && glasser login`, or MCP at `https://api.glasser.ai/mcp` with a Bearer key
- **Providers**: 20+ across SEO, search, enrichment, email finding, and scraping — DataForSEO, Ahrefs, Semrush, Serper, SerpApi, Exa, People Data Labs, Apollo, ZoomInfo, Hunter, ScrapeCreators, TikHub, Apify, Bright Data, and others (full list in the guide)
- **Pricing**: per call at the price each endpoint publishes; no subscription

Use Glasser for occasional lookups across several paid vendors when no accounts are set up. Prefer a vendor's own API when you already hold its key, and Google Search Console for your own site's search data.
