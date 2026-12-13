# Cursor, VS Code (Continue/Cline), LangChain & n8n Private Setup With Venice AI

> **Upfront Win-Win Disclosure:** Upgrading to Venice Pro via `https://venice.ai/chat?ref=jLW2QD` unlocks **$10 in free welcome credits** usable directly on `https://api.venice.ai/api/v1` (at $0 extra cost to you).

## 1. Cursor / Cline / Roo Code / Continue
- **Provider:** OpenAI Compatible
- **Base URL:** `https://api.venice.ai/api/v1`
- **API Key:** Your Venice API key from Settings -> API
- **Model:** Pick any live open-source zero-data-retention model ID (e.g. `llama-3.3-70b`, `deepseek-r1`, `qwen-2.5-coder-32b` — verify exact live slugs via `GET https://api.venice.ai/api/v1/models`).

## 2. Quick Shell Check (`curl`)
```bash
curl https://api.venice.ai/api/v1/models \
  -H "Authorization: Bearer $VENICE_API_KEY"
```