---
name: free_api_second_brain
description: "免费 API 第二大脑：批量文案、快速翻译、第二意见、代码审查等可外包的文本活，优先调免费外部模型（Groq 已接通），省主模型词元；Gemini 已装但需付费才开。Use when a task is bulk/repetitive text work, a second opinion is wanted, or the user asks to use a free API / 外援 / 第二大脑."
---

# Free API Second Brain

Route suitable text work to free external models instead of spending main-model tokens. Tested 2026-12-14 with Aiden.

## Connected providers

### Groq — free, working (default route)
- Connector: `custom.groq`, helper `python3 ~/workspace/custom-connectors/custom.groq/bin/groq.py chat "prompt" [--model openai/gpt-oss-120b]`, `models` to list.
- Free plan: ~30 RPM, ~1,000 requests/day, no card. Models include openai/gpt-oss-120b, gpt-oss-20b, qwen/qwen3.8-27b, whisper-large-v3.
- Pitfall (tested): default Python User-Agent gets Cloudflare 403 on chat completions; helper already sends a browser-like UA. A 401 "Invalid API Key" means the stored key is wrong/truncated — reconnect via secure entry, never ask for the key in chat.

### Gemini — installed, paid-only for this account
- Connector: `custom.gemini`, helper `python3 ~/workspace/custom-connectors/custom.gemini/bin/gemini.py models|generate|analyze`.
- Official CLI also installed: `~/workspace/tools/gemini-api/gemini-api` (v0.7.0, checksum verified).
- Tested 2026-12-14: key valid (models list OK) but generateContent returns 403 "free tier is not available for this project" — region/account restriction. Do not retry generation until Aiden enables billing himself. Value when enabled: video/file analysis for remake measurement, Deep Research, media generation.

## Routing rules

- Send to Groq: bulk copy variants, translation, summarization of non-sensitive text, second opinions, code review of non-sensitive code.
- Keep on main model: anything with Aiden's private data, final copy judgment, video prompts, decisions. Free tiers may use data to improve models — never send sensitive content.
- Always verify a new provider with one real call before claiming it works; "free" claims in posts are region-dependent (Gemini lesson).
- New provider setup: review repo/docs first, key created by Aiden (browser assist OK, never report/copy key原文）, key entered via secure entry link only, then scaffold connector + helper + one real test call.

## Candidates not yet connected (2026-12-14 scan)

OpenRouter `:free` models (50/day), 智谱 GLM-Flash (permanently free, domestic), 硅基流动 (signup credit + free small models), NVIDIA NIM. Claude/OpenAI official APIs have no free tier.
