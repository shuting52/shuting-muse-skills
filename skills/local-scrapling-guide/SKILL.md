---
name: scrapling-guide
description: "Scrapling抓取框架使用边界与待装说明（D4Vinci/Scrapling）：动态页抓取转Markdown、会话型MCP工具、反检测。触发语：Scrapling、扒动态页、抓取转Markdown。当前仅文档、未装依赖，装前须用户确认386MB依赖与浏览器下载。"
---

# Scrapling（仅文档，未安装）

来源：Eric 第7篇 `~/workspace/eric-8/txt/7.txt` 实测转述 + 上游 D4Vinci/Scrapling（BSD-3-Clause，教程记 108,093 星、PyPI v0.5.2；星数/版本未在本机复核）。

## 状态（2026-12-14）
- **未 pip install，未下载浏览器，未起 MCP 服务。** 原因：任务边界不装重型依赖；教程实测 `scrapling[ai]` 依赖约 386MB，浏览器模式还要 `scrapling install` 下 Playwright Chromium。
- 本机已有替代：browser.search/open、Firecrawl 技能（`local-firecrawl`）、Crawl4AI/JinaReader 约定（AGENTS.md 11.4）。日常抓取先用这些。

## 若用户确认要装（待决定项）
1. 独立 venv，不装系统全局：`python3 -m venv ~/.venvs/scrapling` 后装 `scrapling[ai]`（只装基础包会缺抓取器）。
2. 动态渲染才跑 `scrapling install` 下浏览器，先问用户。
3. MCP 走 stdio；开 HTTP 必须带 `--auth-token`/`SCRAPLING_MCP_AUTH_TOKEN`，严禁无鉴权暴露公网。消费版 Muse 远程调用需 HTTPS 隧道/云服务器，另行确认。
4. 0.5.2 工具名已变：旧 `get`/`stealthy_fetch` 报错，新版 17 个会话型工具（make_request、browser_fetch_once、browser_open、browser_network_requests、browser_screenshot 等，教程转述）。
5. 只抓公开页；要登录/Cookie 的页面停下问用户，不导出、不粘贴 Cookie。

## 红线
- 不绕过登录、不抓需授权内容；抓不到如实说，不编。
- 反检测能力只用于公开页正常抓取，不用于批量刷取或规避封禁。
