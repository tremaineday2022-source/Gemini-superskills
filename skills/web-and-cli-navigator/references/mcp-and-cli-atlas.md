# Zero-Auth Free MCP and CLI Atlas (100% Free, Zero Login, Zero API Keys)

## Contents
- [1. Verified 100% Free Zero-Auth MCP Server Catalog](#1-verified-100-free-zero-auth-mcp-server-catalog)
- [2. Copy-Paste Client Configuration Recipes](#2-copy-paste-client-configuration-recipes)
- [3. Cross-Agent SKILL.md Folder Portability](#3-cross-agent-skillmd-folder-portability)
- [4. Token-Survival Rules for Small, Free, and Cheap Models](#4-token-survival-rules-for-small-free-and-cheap-models)

Complete configuration atlas for wiring 100% free, zero-login, no-API-key MCP servers and URL-prefix fallbacks across Google Antigravity (`agy`), Gemini CLI, Claude Desktop, Claude Code, Cursor, VS Code, Cline, Qwen Code, and local free models (Ollama, LM Studio, Open WebUI, `llama.cpp`).

## 1. Verified 100% Free Zero-Auth MCP Server Catalog

Every server below runs locally via `npx` / `uvx` or connects via keyless Streamable HTTP with **zero paid subscriptions, zero OAuth signups, and zero API keys**:

| Server / Tool | Transport | Command or Keyless URL | Best Use Case |
| :--- | :--- | :--- | :--- |
| **Playwright MCP** | `stdio` (`npx`) | `npx -y @playwright/mcp@latest --extension` | Accessibility-tree browser snapshots & clicks inside your real local browser session |
| **Chrome DevTools MCP** | `stdio` (`npx`) | `npx -y chrome-devtools-mcp@latest` | Live console errors, network requests, DOM inspection, and performance traces |
| **DuckDuckGo Search MCP** | `stdio` (`uvx`) | `uvx duckduckgo-mcp-server` | Unlimited keyless web search + `fetch_content` page reader |
| **Fetch Markdown MCP** | `stdio` (`uvx`) | `uvx mcp-server-fetch` | Clean HTML-to-Markdown URL extraction with bounded `max_length` |
| **You.com Free MCP** | `http` (Remote) | `https://api.you.com/mcp?profile=free` | Zero-install remote web search & extraction for HTTP-capable MCP clients |
| **Context7 Docs MCP** | `http` / `npx` | `https://mcp.context7.com/mcp` | Version-accurate live SDK & framework docs (prevents hallucinated APIs) |
| **DeepWiki MCP** | `http` (Remote) | `https://mcp.deepwiki.com/mcp` | Keyless architecture Q&A and wiki docs across public GitHub repositories |
| **grep.app Code Search** | `http` (Remote) | `https://mcp.grep.app` | Instant real-world code pattern search across millions of public repos |
| **Microsoft Learn MCP** | `http` (Remote) | `https://learn.microsoft.com/api/mcp` | Official keyless Microsoft, TypeScript, VS Code, .NET, and Azure docs |
| **Desktop Commander** | `stdio` (`npx`) | `npx -y @wonderwhy-er/desktop-commander@latest` | Local terminal commands, ripgrep search, and surgical file diffs |
| **Sequential Thinking** | `stdio` (`uvx`/`npx`) | `uvx mcp-sequential-thinking` | Structured step-by-step working notes for small models & hard debugging |
| **Jina Reader Prefix** | Zero-MCP URL | Prepend `https://r.jina.ai/` to any URL | Turns any public webpage into clean ad-free Markdown in any URL-capable chat |

## 2. Copy-Paste Client Configuration Recipes

### Recipe A: Google Antigravity (`~/.gemini/config/mcp_config.json`), Gemini CLI, Claude Desktop, Cursor & Cline

Standard `mcpServers` JSON format combining local browser/search/fetch tools:

```json
{
  "mcpServers": {
    "playwright-ext": {
      "command": "npx",
      "args": ["-y", "@playwright/mcp@latest", "--extension"]
    },
    "ddg-search": {
      "command": "uvx",
      "args": ["duckduckgo-mcp-server"]
    },
    "fetch-md": {
      "command": "uvx",
      "args": ["mcp-server-fetch"]
    },
    "context7": {
      "url": "https://mcp.context7.com/mcp"
    },
    "deepwiki": {
      "url": "https://mcp.deepwiki.com/mcp"
    }
  }
}
```

Remote zero-install option (for HTTP-capable MCP clients):

```json
{
  "mcpServers": {
    "you-free-search": {
      "type": "http",
      "url": "https://api.you.com/mcp?profile=free"
    }
  }
}
```

### Recipe B: VS Code and GitHub Copilot (`.vscode/mcp.json`)

VS Code uses `"servers"` (not `"mcpServers"`) and explicit `"type": "stdio"`:

```json
{
  "servers": {
    "playwright-ext": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@playwright/mcp@latest", "--extension"]
    },
    "ddg-search": {
      "type": "stdio",
      "command": "uvx",
      "args": ["duckduckgo-mcp-server"]
    },
    "fetch-md": {
      "type": "stdio",
      "command": "uvx",
      "args": ["mcp-server-fetch"]
    }
  }
}
```

### Recipe C: Local Free Models (Ollama, Open WebUI, `llama.cpp` via `mcpo`)

Expose any zero-auth stdio MCP server locally to Open WebUI or local OpenAI-compatible models using `mcpo` (bind strictly to `127.0.0.1` so local tools are never exposed to outside networks):

```bash
uvx mcpo --host 127.0.0.1 --port 8000 --api-key "local-only" -- uvx mcp-server-fetch
```

### Recipe D: One-Line CLI Registration (Claude Code, Gemini CLI, Qwen Code)

```bash
# Claude Code
claude mcp add playwright-ext -- npx -y @playwright/mcp@latest --extension
claude mcp add ddg-search -- uvx duckduckgo-mcp-server
claude mcp add fetch-md -- uvx mcp-server-fetch

# Gemini CLI
gemini mcp add ddg-search uvx duckduckgo-mcp-server
gemini mcp add fetch-md uvx mcp-server-fetch

# Qwen Code
qwen mcp add desktop-cmd -- npx -y @wonderwhy-er/desktop-commander@latest
```

## 3. Cross-Agent `SKILL.md` Folder Portability

The `SKILL.md` Agent Skills open standard works across 40+ AI tools without rewriting:

- **Universal Project Folder:** Copy the `web-and-cli-navigator/` folder into `.agents/skills/web-and-cli-navigator/` (read natively by Antigravity, Codex, VS Code, GitHub Copilot, Cursor, and Gemini CLI) and `.claude/skills/web-and-cli-navigator/` (read by Claude Code, Cursor, and VS Code).
- **Web Chat Skill Uploads (Claude & ChatGPT):** Zip the `web-and-cli-navigator/` folder and upload it in Skills/Custom GPT knowledge settings (if Claude's browser ZIP uploader enforces a 200-character frontmatter description cap, trim `description` in the ZIP copy to one short sentence).

## 4. Token-Survival Rules for Small, Free, and Cheap Models

1. **Prune Active Servers to 2 or 3 Max:** Loading 40+ MCP tool schemas at once overwhelms 8B-14B local models and drains free-tier context windows. Enable only what the task needs (for example, `fetch-md` + `playwright-ext`).
2. **One Tool Call Per Turn:** Do not force parallel multi-tool calls on small models; run `observe / snapshot -> inspect result -> run 1 click / fill or 1 read-only shell command`.
3. **Chunk Every Web Read:** Always pass `max_length: 4000` on `mcp-server-fetch` or `duckduckgo-mcp-server` `fetch_content`, and paginate with `start_index` only if the target form or instruction is further down the page.
