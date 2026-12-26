---
name: pkm-markdown-vaults-and-future-proofing
description: Future-proof plain-text Markdown vault architecture using flat folders, ISO date prefixes, lightweight YAML frontmatter, Maps of Content (MOCs), and AI-ready context notes. Use when organizing Obsidian/local vaults so notes survive decades and work seamlessly with AI assistants.
---

# Plain-Markdown Vaults & Decades-Long Future-Proofing

Proprietary note apps come and go; **plain-text `.md` files + standard folders** will still open cleanly in 2055—and drop directly into any AI assistant (Gemini, Claude, Cursor, local LLMs) with zero export friction!

## 1. The 5 Rules of a Clean, Indestructible Vault

1. **Keep Folders Shallow (`<= 2–3 Levels Deep`):** Deep nested hierarchies create filing paralysis ("Does this go in `Work/2026/Clients/Tech/Notes` or `Projects/Tech`?"). Rely on **search + clean filenames + Maps of Content (MOCs)**.
2. **ISO Dates & Predictable Filenames:** Prefix time-bound notes with **`YYYY-MM-DD_topic-slug.md`** (sorts chronologically forever on every OS!). Keep evergreen notes clean and title-searchable (`pricing-strategy-notes.md`).
3. **Minimal YAML Frontmatter (Max 3–5 Fields!):** Don't create 15 mandatory metadata properties you'll hate filling out! Stick to:
   - `title`, `created`, `status` (`seed` / `active` / `done`), `tags` (2–3 max).
4. **Use Maps of Content (MOCs) Instead of Rigid Folders:** When a topic grows past ~8 notes, create one index note (`MOC_Home_Renovation.md`) linking the key notes in logical order.
5. **Maintain 1 `00_AI_Context_Profile.md`:** A crisp 1-page note describing your role, active projects, preferences, and constraints so you can paste or attach instant context to any AI chat!

Consult `references/plain-markdown-vault-architecture.md` for copy-ready note templates and MOC starter patterns.
