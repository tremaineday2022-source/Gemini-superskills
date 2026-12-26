# 🔌 $0 Zero-Auth MCP & Connectors Setup Guide (Zero API Keys, Zero Logins!)

Every MCP configuration in this folder is **100% free, requires zero paid subscriptions, and needs zero API keys**!

## 📂 Which JSON Preset Should You Pick?

| File | Servers Loaded | Best For |
| :--- | :---: | :--- |
| [`fast-daily-driver-mcp.json`](fast-daily-driver-mcp.json) | **5** (`working_notes`, `context7`, `deepwiki`, `fetch_md`, `you_free_search`) | ⚡ **Fastest daily driver!** Ultra-low token overhead, instant live docs & web reading. |
| [`global-zero-auth-mcp.json`](global-zero-auth-mcp.json) | **10** (Adds `gh_grep`, `ms_learn`, `ddg_search`, `arxiv`, `wikipedia`) | 🌐 **Global Research & Docs Brain** for Antigravity, Gemini CLI, Claude Desktop & Cursor. |
| [`project-coding-and-browser-mcp.json`](project-coding-and-browser-mcp.json) | **5** (`serena` LSP, `git_local`, `chrome_devtools`, `playwright_ext`, `memory`) | 🛠️ **Deep Coding & UI Debugging** — turn on per-project when building or fixing apps. |
| [`3d-blender-huggingface-mcp.json`](3d-blender-huggingface-mcp.json) | **5** (`blender` MCP + Poly Haven CC0, `huggingface` MCP, `context7`, `memory`, `fetch_md`) | 🎮 **Live Blender 3D Scene Control, Free CC0 PBR Textures & Hugging Face Hub!** |
| [`vscode-copilot-mcp.json`](vscode-copilot-mcp.json) | **3** (`playwright-ext`, `ddg-search`, `fetch-md`) | 💻 Drop directly into `.vscode/mcp.json` for VS Code & GitHub Copilot. |
| [`full-15-server-arsenal-mcp.json`](full-15-server-arsenal-mcp.json) | **18** (Complete Zero-Auth Arsenal) | 🚀 Master catalog to pick & toggle servers inside custom AI apps (do not enable all 18 at once on small models!). |

## ⚡ 1-Minute Prerequisite Check (For Local `npx` & `uvx` Tools)

Remote HTTP servers (`context7`, `deepwiki`, `gh_grep`, `ms_learn`, `you_free_search`) work immediately with **zero local install**! For local `stdio` servers:
1. **Node.js (v20+):** powers `npx` servers (`@playwright/mcp`, `chrome-devtools-mcp`, `server-memory`).
2. **`uv` (`uvx`):** powers instant isolated Python MCP tools (`duckduckgo-mcp-server`, `mcp-server-fetch`, `arxiv-mcp-server`, `serena`).
   - macOS / Linux: `curl -LsSf https://astral.sh/uv/install.sh | sh`
   - Windows PowerShell: `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`

## 🚀 Where to Drop Your Chosen Config

- **Google Antigravity (`agy`):** Copy into `~/.gemini/config/mcp_config.json` (or manage live with `/mcp`).
- **Gemini CLI:** Merge `"mcpServers"` into `~/.gemini/settings.json` (or project `.gemini/settings.json`).
- **Claude Code / Cursor:** Save as `.mcp.json` (or `.cursor/mcp.json`) at your workspace root.
- **VS Code:** Copy [`vscode-copilot-mcp.json`](vscode-copilot-mcp.json) to `.vscode/mcp.json`.
- **Ollama / Open WebUI / Local LLMs:** Bridge any stdio MCP locally via `mcpo`:
  ```bash
  uvx mcpo --host 127.0.0.1 --port 8000 --api-key "local-only" -- uvx mcp-server-fetch
  ```
