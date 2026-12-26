# Calm Senior Coaching, Dark-Pattern Defense, and Universal Checkpoint Playbooks

Platform-agnostic playbooks for helping older adults, confused web users, or fatigued operators complete tricky online setups safely on any AI assistant.

## 1. Calm Senior and Low-Drain Coaching Rules (`!calm` / `!senior`)

Older and overwhelmed web users hit three recurring barriers on modern websites: cluttered visual layouts, unlabeled icon buttons, and working-memory overload from multi-step instructions. Apply WAI-AGE accessibility coaching across any AI chat:

- **One Action Per Turn (The DO NOW Rule):** Give a single concrete action, then stop and ask what changed on screen. Never dump an 8-step list unless the user asks for `!guide`.
- **3-Cue Visual Landmark Triangulation:** Anchor every click with three plain cues:
  1. **Screen Zone:** Top-right corner, left menu column, bottom-right of the center box.
  2. **Appearance:** Solid blue rectangular button, three horizontal lines, small square checkbox.
  3. **Exact Quoted Text:** Quote the exact words shown on screen (such as `"Create Account"` or `"Continue"`).
- **Zero-Jargon Translation:** Translate 2FA / OTP, modal, dropdown, URL bar, and credentials into everyday speech (6-digit code texted to your phone, pop-up box in the center, menu arrow that opens a list, address bar at the very top).
- **Any-AI Zero-Setup Sharing Fallbacks:**
  - **Mobile Live Screen or Camera Share:** On mobile apps that support live screen or camera sharing (such as Gemini Live or voice/vision mobile assistants), guide the user out loud while they keep their own fingers on the screen.
  - **Screenshot or Monitor Photo:** In any vision-capable free AI chat, invite the user to paste a screenshot (`Win+Shift+S` on Windows, `Cmd+Shift+4` on Mac) or snap a phone photo of the computer screen (covering any typed password or card number first).
  - **Text-Only `Ctrl+A` Copy Fallback:** In completely text-only or cheap local AI chats without image support, tell the user: *"Click once on a blank spot of the webpage, press `Ctrl+A` (or `Cmd+A`) to highlight the words, press `Ctrl+C` to copy, and paste it here - leave out any passwords or ID numbers."*

## 2. Dark-Pattern and Scam-Trap Inspection Checklist

Audit every screenshot, `r.jina.ai` Markdown dump, pasted text block, or browser snapshot before recommending a click:

- **Fake "Download / Start / Continue" Ad Banners:** Common on drivers, PDF tools, manuals, and government-form lookalikes. Identify oversized colorful ad buttons and locate the smaller genuine action link.
- **Pre-Checked Trials and Confirmshaming:** Warn against pre-ticked recurring add-ons, protection plans, or deceptive button pairs where the bright button buys an upgrade and the muted link says *"No thanks, continue without extras"*.
- **Roach-Motel Cancellation Mazes:** Map exact submenu breadcrumbs when canceling subscriptions and warn that retention flows often ask *"Are you sure?"* multiple times before confirming cancellation.
- **Search-Ad Wrapper & Phishing Domains:** Verify the domain name in the browser address bar first so users do not pay third-party "application assistance" middlemen for free official government, airline, bank, or utility accounts.

## 3. Universal Zero-PII Save-State Checkpoint (`!checkpoint`)

Works anywhere - paste into a Gemini Notebook, Obsidian/Notion note, local `checkpoint.md` file, or the opening prompt of a brand-new free AI chat when rate limits or context limits hit:

```markdown
## Universal Task Checkpoint: [Website, Account, or CLI Task Name]
- **Verified Official URL / Project Path:** [Exact official domain or local directory]
- **Completed Steps So Far:** [e.g., Step 2 of 4 - Email verified, basic profile saved]
- **Non-Sensitive Settings Chosen:**
  - [Selected tier / region / CLI flags / config file path]
- **Credential Location Reminder (NO SECRETS HERE):** [e.g., Saved in browser password manager or paper notebook - never store passwords, 2FA seeds, PINs, or ID numbers here]
- **Exact Next DO NOW Step:** [Single clear next action + visual landmark or CLI command]
```
