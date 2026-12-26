# Agent Skill Pre-Release Quality Checklist

Run this audit before saving or sharing any new AI Skill:

- [ ] **Frontmatter Valid**: Starts with `---`, has kebab-case `name`, and a clear, specific `description` including `"Use when..."` trigger conditions.
- [ ] **No Bloat**: `SKILL.md` is crisp, scannable, and under ~250 lines; heavy lookup tables live in `references/`.
- [ ] **Actionable Over Generic**: Contains concrete rules, decision matrices, failure modes, and exact workflows—not generic advice like *"write good code."*
- [ ] **Links Intact**: Every `references/...` or `scripts/...` path mentioned in `SKILL.md` actually exists on disk.
- [ ] **Scripts Tested**: Every script in `scripts/` executes cleanly with exit code `0`, uses minimal/zero external dependencies, and verifies real output.
- [ ] **Cross-Model Portable**: No brittle model-only hacks; works smoothly on Gemini, Claude, ChatGPT, DeepSeek, Grok, and local LLMs.
- [ ] **Quick-Start Lean**: Companion `QUICK_START` prompt stays `<= 650` estimated tokens.
