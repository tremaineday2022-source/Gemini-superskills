# 👋 Gemini Community Superskills Pack — Human Quickstart Guide

Everything in this repository is packaged in **exact, zero-loss UTF-8 format** so nothing gets cut off, escaped, or mangled when sharing across Gemini accounts, mobile devices, or coding IDEs!

## ⚡ Option A: Install Into Your Gemini Account (Easiest 30-Second Way!)

1. Download **`gemini-community-superskills-pack.zip`** (or **`GEMINI_SUPERSKILLS_MASTER_ZERO_LOSS.txt`**) from the top of this repo.
2. Open a fresh chat in **Gemini** (`gemini.google.com` or the Gemini App) and attach the file.
3. Paste this exact prompt:

```text
Read guides/AI_SETUP_AND_IMPORT_GUIDE.md (or the AI Auto-Installer section at the top of the .txt file) first. Then install the skills inside skills/ into my account verbatim, keeping every SKILL.md and references/*.md file separated with its exact relative path, YAML frontmatter, and code blocks intact without summarizing or dropping any lines.
```

> **Pro Tip:** Want to watch each confirmation card pop up cleanly in Gemini Chat? Ask Gemini to install **1–2 skills per turn** (starting with the 3 Flagship Superskills: `advanced-research-and-reporting`, `web-and-cli-navigator`, and `multi-agent-task-splitter`)!

## 💻 Option B: Install Into Google Antigravity (`agy`), Gemini CLI, Claude Code, Cursor, or VS Code

Clone the repo and copy `skills/` straight into your global or project skills folder:

```bash
git clone https://github.com/tremaineday2022-source/Gemini-superskills.git
cd Gemini-superskills

# Global install for Google Antigravity & Gemini CLI + Zero-Auth MCP Connectors
mkdir -p ~/.gemini/skills ~/.agents/skills ~/.gemini/config
cp -R skills/* ~/.gemini/skills/
cp -R skills/* ~/.agents/skills/
cp mcp-configs/global-zero-auth-mcp.json ~/.gemini/config/mcp_config.json
```

## 💎 Option C: Supercharge a Mobile Gemini Gem (51 Bonus Domain Suites Included!)

1. Open the **Gemini App** → tap **Gems** → **New Gem**.
2. Open `bonus-51-gemini-gem-suites/04_GEMINI_GEM_ROUTER_INSTRUCTIONS.txt` and paste it into **Instructions**.
3. Attach `GEMINI_SUPERSKILLS_MASTER_ZERO_LOSS.txt` (or `bonus-51-gemini-gem-suites/01_ULTIMATE_AI_SKILLS_SUPERDOC.md` for all 51 domain suites!) under **Knowledge (Files)** and tap **Save**!

## 🌍 Option D: Free Web AIs (ChatGPT, Claude Web, DeepSeek, Qwen) & Local Models (Ollama, LM Studio)

- **Pocket Copy-Paste Prompts (Zero Install):** Open `skills/web-and-cli-navigator/references/universal-portable-prompt.md` or `skills/multi-agent-task-splitter/references/swarm-board-and-portable-prompt.md` and paste the pocket block into message #1 of any AI chat!
