# Venice AI Private OpenAI-Compatible API, MCP & Studio Starter Kit (`?ref=BP-eH2` — +$10 Free Credits)

[![Claim $10 Venice Credits](https://img.shields.io/badge/Venice_Pro_Bonus-%2B%2410_Free_Credits_(BP--eH2)-e11d48?style=for-the-badge)](https://venice.ai/chat?ref=BP-eH2)
[![Privacy](https://img.shields.io/badge/Privacy-Zero_Data_Retention_(TEE_%2F_E2EE)-10b981?style=for-the-badge)](https://titanguard132.github.io/venice-ai-private-guide/)
[![MCP Server](https://img.shields.io/badge/Official_MCP-%40veniceai%2Fmcp--server-38bdf8?style=for-the-badge)](https://titanguard132.github.io/venice-ai-private-guide/venice-mcp-server-setup.html)
[![Global Payments](https://img.shields.io/badge/190%2B_Countries-Card_%2B_USDC-f59e0b?style=for-the-badge)](https://titanguard132.github.io/venice-ai-private-guide/venice-ai-usdc-crypto-global-190-countries-2026.html)

**Private, zero-data-retention AI with 200+ open-source & frontier models, Flux/Kling/Veo Studio, drop-in OpenAI-compatible API (`api.venice.ai/api/v1`), and official `@veniceai/mcp-server` — available in 190+ countries with card or USDC.**

---

### Transparent Win-Win: Direct Signup vs. Verified Referral Link (`BP-eH2`)

| Path | Cost to You | Bonus Credits You Get | Supports This Free Open-Source Repo? |
| :--- | :--- | :--- | :--- |
| **Direct Signup (`venice.ai`)** | $18/mo (same) | **$0** bonus credits | No ($0) |
| **Via Verified Link ([`venice.ai/chat?ref=BP-eH2`](https://venice.ai/chat?ref=BP-eH2))** | **$18/mo ($0 extra)** | **+$10 Free Pro & API Credits** upon Pro upgrade | **Yes (+$10 credits to maintainer)** |

```text
[1. Click ?ref=BP-eH2] ──▶ [2. Stay in Same Tab after /chat/agent redirect] ──▶ [3. Upgrade to Pro] ──▶ +$10 Credits for BOTH Sides
```

> **Quick Attribution Tip & Upfront Disclosure:** Clicking [`https://venice.ai/chat?ref=BP-eH2`](https://venice.ai/chat?ref=BP-eH2) cleanly redirects the address bar to `/chat/agent` without showing a guest banner. **Stay in the same browser tab** (and pause ad-blockers briefly) while creating your account and upgrading to Venice Pro so your **+$10 bonus credits** attach properly. Under Venice's official **Give $10, Get $10** program, both you and the maintainer receive **$10 in platform & API credits** upon Pro upgrade at **$0 extra cost** to you *(awarded as credits for API, Video Studio, and frontier models — not a checkout discount)*.

---

## 30-Second Runnable Quickstart (Python, TypeScript, Cursor & Official MCP)

```bash
pip install -r requirements.txt
export VENICE_API_KEY="your_venice_api_key"
python examples/python_private_chat.py
```

### Official `@veniceai/mcp-server` Config (Claude Desktop, Cursor, Windsurf & Cline)

```json
{
  "mcpServers": {
    "venice": {
      "command": "npx",
      "args": ["-y", "@veniceai/mcp-server"],
      "env": {
        "VENICE_API_KEY": "YOUR_VENICE_API_KEY"
      }
    }
  }
}
```

### Included Ready-to-Run Examples

- **Python Private Streaming Chat (Zero Data Retention):** [`examples/python_private_chat.py`](./examples/python_private_chat.py)
- **Python Private Image Generation (Flux):** [`examples/python_flux_image.py`](./examples/python_flux_image.py)
- **TypeScript / Node OpenAI SDK Starter:** [`examples/typescript_openai_sdk.ts`](./examples/typescript_openai_sdk.ts)
- **Cursor, Cline, Continue, LangChain & n8n Config:** [`examples/cursor_mcp_setup.md`](./examples/cursor_mcp_setup.md)
- **Dedicated Venice MCP Starter Repo:** https://github.com/TitanGuard132/venice-mcp-quickstart

---

## Why Developers, Teams & Creators Switch to Venice AI

1. **True Zero-Data-Retention Privacy (TEE & E2EE):** Conversations stay encrypted locally in your browser. Native open-source models never log or train on your prompts (with hardware-verified TEE and client-side E2EE privacy options), and third-party frontier models are accessed through anonymized proxies.
2. **Uncensored Open-Source Freedom:** Run DeepSeek, Llama, Qwen, Mistral, and uncensored variants without false-positive refusals on security/red-team research, fiction, legal/medical study, or technical analysis.
3. **200+ Models + Video/Image Studio in One $18/mo Pro Plan:** Unlimited text chat, up to 1,000 Flux images/day (upscaling & background removal), AI Video Studio (Kling, Runway, Veo, PixVerse, Vidu, Seedance), and audio/SFX.
4. **Drop-In OpenAI-Compatible Private API + Official MCP:** Spend your free **+$10 referral credits** directly on `https://api.venice.ai/api/v1` or via `@veniceai/mcp-server` inside Claude Desktop, Cursor, Windsurf, Cline, and Python/Node agents.
5. **Global Card & USDC Access (190+ Countries):** Accessible worldwide with standard payment cards or USDC crypto credits.

---

## Interactive Developer Guides, Benchmarks & Multilingual Hubs

- **Claim +$10 Free Venice Pro & API Credits (`BP-eH2`):** https://venice.ai/chat?ref=BP-eH2
- **Interactive Venice AI Hub & Use-Case Matcher:** https://titanguard132.github.io/venice-ai-private-guide/
- **Official `@veniceai/mcp-server` Setup Guide (Claude / Cursor / Windsurf / Cline):** https://titanguard132.github.io/venice-ai-private-guide/venice-mcp-server-setup.html
- **Venice AI ROI & Subscription Consolidation Calculator:** https://titanguard132.github.io/venice-ai-private-guide/venice-ai-roi-calculator.html
- **Private OpenAI-Compatible API Setup (`api.venice.ai/api/v1`):** https://titanguard132.github.io/venice-ai-private-guide/venice-ai-api-developers.html
- **Venice AI vs. OpenRouter & Together AI API Benchmark:** https://titanguard132.github.io/venice-ai-private-guide/venice-ai-vs-openrouter-together-api-2026.html
- **Venice AI vs. ChatGPT Plus vs. Claude Pro:** https://titanguard132.github.io/venice-ai-private-guide/venice-ai-vs-chatgpt-claude.html
- **Venice Studio (Flux Images + Kling / Veo / Runway Video):** https://titanguard132.github.io/venice-ai-private-guide/venice-ai-studio-video-image.html
- **Worldwide 190+ Countries Card & USDC Crypto Guide (`BP-eH2`):** https://titanguard132.github.io/venice-ai-private-guide/venice-ai-usdc-crypto-global-190-countries-2026.html
- **EU GDPR / DSGVO / RGPD Private AI Teams Guide:** https://titanguard132.github.io/venice-ai-private-guide/venice-ai-gdpr-dsgvo-teams-eu-2026.html
- **Why Employers, Agencies & Founders Switch to Venice AI:** https://titanguard132.github.io/venice-ai-private-guide/venice-ai-for-businesses-employers.html
- **Promo Code vs. $10 Referral Credit Rules:** https://titanguard132.github.io/venice-ai-private-guide/venice-ai-promo-referral-code-2026.html
- **راهنمای تعاملی فارسی ونیس ای‌آی (۱۰ دلار اعتبار رایگان):** https://titanguard132.github.io/venice-ai-private-guide/fa.html
- **راهنمای تخصصی کارفرمایان و تیم‌های فنی (فارسی):** https://titanguard132.github.io/venice-ai-private-guide/venice-ai-employers-fa.html

---

## Verified External Developer Mirrors & Quick References

- **Rentry Permanent Bilingual Reference Card (`BP-eH2`):** https://rentry.co/venice-ai-10-credits-bp-eh2
- **Hashnode Developer API Deep Dive:** https://privateaiguide.hashnode.dev/drop-in-private-openai-compatible-api-with-zero-data-retention-python-cursor-mcp-10-venice-credits
- **GitHub Public Gist (Full Venice AI Overview):** https://gist.github.com/TitanGuard132/2d9f24531128ce39f7b5cb3562706c48
- **GitHub Public Gist (Private OpenAI-Compatible API Setup):** https://gist.github.com/TitanGuard132/8678d34f5f9e29fe5adef8e707c227ad
- **GitHub Public Gist (Employers & Agencies Privacy/ROI Checklist):** https://gist.github.com/TitanGuard132/73351e4bed5aab9a608bd38d8c809dbc
- **Telegraph Instant-View (EN — Overview & $10 Credits):** https://telegra.ph/Venice-AI-Referral-Bonus--Free-Pro--API-Credits-Private-Uncensored-AI--200-Models-12-09
- **Telegraph Instant-View (EN — Private OpenAI API):** https://telegra.ph/Private-OpenAI-Compatible-AI-API-Zero-Data-Retention--Free-Venice-Credits-12-09
- **Telegraph Instant-View (FA — معرفی کامل و ۱۰ دلار هدیه):** https://telegra.ph/هوش-مصنوعی-خصوصی-و-بدون-سانسور-ونیس-Venice-AI--دریافت-۱۰-دلار-اعتبار-رایگان-پرو-12-09
- **Companion Track 1 Developer Stack — Webshare Official Remote MCP + 10 FREE Proxies (No Card):** https://github.com/TitanGuard132/webshare-mcp-ai-agent-starter
