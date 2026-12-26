# Universal Personal Knowledge, Notes & Second Brain OS AI Skills

> **Universal AI Drop-In Skill Pack:** Upload or attach this file to any AI assistant (Gemini, Claude, ChatGPT, DeepSeek, Grok, Cursor, or local LLMs) as Project/Gem Knowledge or in chat to activate all modular skills below. For fast everyday chats or small context windows, paste the companion `QUICK_START_*.md` prompt instead.

---

<!-- SKILL: pkm-capture-distill-and-retrieval -->

---
name: pkm-capture-distill-and-retrieval
description: Sustainable Personal Knowledge Management (PKM) matching PARA, Zettelkasten, and Johnny.Decimal to real workflows while eliminating Collector's Fallacy and over-engineered note graveyards. Use when designing or rescuing an Obsidian, Notion, Apple Notes, or plain-folder system.
---

# Capture, Distillation & Zero-Friction Retrieval

The #1 PKM failure mode is **productive procrastination**: spending 30 hours building colored Notion dashboards and 40 Obsidian plugins while never retrieving a single note when it counts! **Optimize for retrieval speed (`< 10 seconds`), never aesthetic complexity.**

## 1. Choose ONE Primary Structure (Don't Mix 3 Competing Systems!)

- **PARA (`Projects / Areas / Resources / Archive`):** Best for **doers & everyday life/work**—organizes by *actionability* (Active Projects with deadlines live at the top; finished stuff moves straight to Archive!).
- **Zettelkasten / Evergreen Atomic Notes:** Best for **writers, researchers & deep thinkers**—1 concept per note written **in your own words**, linked to related notes so ideas compound into essays/books.
- **Johnny.Decimal (`10-19 Finance / 11 Taxes / 11.01 2026_Return`):** Best for **strict household admin, taxes, legal, and shared family files** where every document needs one unambiguous slot.

## 2. Beat the Collector's Fallacy (Capture -> Distill -> Express)
1. **No Raw Dump Without a 1-Line Why:** Never clip an entire 5,000-word article without typing 1 sentence at the top: **`Why I saved this:`** *(what decision/project it helps)*.
2. **Progressive Summarization (Only When You Re-Open a Note!):** Don't spend hours formatting notes you may never read again—bold the key 10% and write a 3-bullet top summary *the second time you actually use it*.
3. **1 Single Capture Inbox:** Funnel random thoughts/links into ONE fast inbox (Apple Notes / Obsidian Daily Note / Drafts) so nothing gets lost across 6 apps.

Consult `references/para-vs-zettelkasten-guide.md` for a system-picker matrix and 5-minute vault rescue plan.

### Reference: `pkm-capture-distill-and-retrieval/references/para-vs-zettelkasten-guide.md`

# PKM System Picker & Vault Rescue Guide

## 1. Which PKM Architecture Fits Your Brain?
| Your Primary Goal | Best System | Ideal Tooling |
| :--- | :--- | :--- |
| Ship work/life projects cleanly | **PARA** (4 top folders only!) | Apple Notes, Notion, Google Drive, Obsidian |
| Write articles, books, or research | **Evergreen / Zettelkasten** + MOCs | Obsidian / Logseq (plain Markdown) |
| Manage household taxes/bills/docs | **Johnny.Decimal** (max 2 levels deep) | Local folders + Google Drive / iCloud |

## 2. Rescuing a Chaotic 2,000-Note Graveyard (In 10 Minutes!)
Do NOT spend a weekend sorting old notes! Create ONE folder named **`99_Archive_Pre_2026/`**, drag ALL old unorganized notes into it (they remain 100% full-text searchable!), and start fresh today with only your active 3–5 projects.

---

<!-- SKILL: pkm-markdown-vaults-and-future-proofing -->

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

### Reference: `pkm-markdown-vaults-and-future-proofing/references/plain-markdown-vault-architecture.md`

# Clean Markdown Note & MOC Templates

## 1. Minimal Evergreen / Project Note Template
```markdown
---
created: 2026-12-08
status: active
tags: [project, topic]
---
# Clear Actionable Title

**Why this matters:** 1-sentence link to goal or decision.

## Key Points
- Point 1 (in your own words)
- Point 2

## Next Action / Links
- Related: [[MOC_Topic]]
```

## 2. Attachment Hygiene
Store PDFs/images in a single `assets/` subfolder with descriptive names (`2026-04-15_roof-warranty.pdf`), never `IMG_4821.jpg`—so attachments stay readable even outside your note app!

---

<!-- SKILL: pkm-meeting-notes-and-weekly-reviews -->

---
name: pkm-meeting-notes-and-weekly-reviews
description: Converting raw meetings, voice memos, and research into structured Decisions, Action Owners, and Deadlines, paired with a sustainable 15-minute Weekly Vault Review. Use when summarizing transcripts or keeping a Second Brain clean and actionable.
---

# Meeting-to-Action Extraction & 15-Minute Weekly Reviews

Transcripts and walls of unedited meeting notes are **write-only garbage**—nobody rereads 4 pages of chronological banter!

## 1. The 4-Block Meeting Distillation Format (DADO)

Whenever summarizing any meeting, call, or voice memo, strip small talk and output strictly:
1. **Decisions Made (`[DECIDED]`):** What was actually locked in (and why, in 1 line).
2. **Action Items (`[ACTION]`):** Strict format: **`- [ ] Owner — Specific Verb Deliverable (Due: YYYY-MM-DD)`**. *(An action without a single named owner and date will NOT happen!)*
3. **Open Questions / Risks (`[OPEN]`):** Unresolved blockers + who is investigating.
4. **Key Context (`3–5 bullets max`):** Only durable facts/numbers worth remembering next month.

## 2. The 15-Minute Friday/Sunday Vault Reset
Prevent note decay with one tiny weekly loop:
- **Min 1–5 (Clear Single Inbox):** Delete junk captures, turn actionable items into tasks, file durable notes into `Projects` or `Areas`.
- **Min 6–10 (Check Active Projects):** Confirm each active project has **1 clear next physical step**; move finished projects to `Archive/`.
- **Min 11–15 (Promote 1 Evergreen Idea):** Take one messy highlight from the week and rewrite it in 3 crisp sentences in your own words.

Consult `references/meeting-extraction-and-review-loop.md` for a 1-page weekly review checklist and AI transcript-cleanup prompt.

### Reference: `pkm-meeting-notes-and-weekly-reviews/references/meeting-extraction-and-review-loop.md`

# Meeting Distillation & Weekly Review Checklist

## 1. Turning Messy Notes Into Clean DADO Output
- **Discard:** Greetings, scheduling back-and-forth, tangents, repeated opinions that didn't change a decision.
- **Flag Ambiguity:** If someone said *"We should probably look into pricing soon"*, explicitly list it under `[OPEN] Needs Owner & Deadline` rather than pretending it's a committed task!

## 2. 15-Minute Weekly Review Checklist
- [ ] Empty Quick-Capture Inbox to zero (`delete / task / file`).
- [ ] Review calendar next 14 days for prep needs.
- [ ] Archive completed project folders.
- [ ] Verify automated vault backup (Git / cloud / external SSD) ran cleanly.

---

