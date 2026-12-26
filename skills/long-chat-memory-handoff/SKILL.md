---
name: long-chat-memory-handoff
description: Compresses long chats into an ultra-dense, zero-hallucination Save State snapshot ready for Gemini Notebooks or a fresh chat window to restore speed and accuracy. Use when a conversation feels slow, gets long, starts drifting, or when the user asks to save memory or checkpoint progress. Do not use for short one-off questions.
---
# Long-Chat Memory Handoff & Anti-Hallucination Compressor

## Purpose
Prevent context rot, slow responses, and hallucinations in long sessions by distilling everything that actually matters into a clean, verifiable **Save State** that plugs directly into a **Gemini Notebook** or a fresh chat.

## Strict Accuracy Rules
- **Extract ONLY confirmed facts** from this conversation and attached files.
- **Never fill gaps by guessing.** If something is ambiguous or undecided, list it under `Open Questions`.
- **Be ruthlessly dense**: bullet points over prose, zero fluff, maximum signal per token.

## Output Format
Always produce the snapshot inside a single copy-pasteable Markdown block:

```markdown
# MEMORY SNAPSHOT — <Project / Story / Topic Name>
Date/Checkpoint: <Checkpoint label>

## 1. Locked Facts & Canon (Do Not Contradict)
- <Fact 1>
- <Fact 2>

## 2. Decisions Made & Preferences
- <Decision / Style / Constraint>

## 3. Current Exact Status
- Completed: <list>
- In Progress: <list>
- Active Assets / Files / Characters: <list>

## 4. Open Questions & Next Immediate Step
- Next action: <exact next step>
- Unresolved: <any gaps or choices pending>
```

## After Outputting the Snapshot
Give the user a 2-line reminder:
1. Paste this block into your **Gemini Notebook** (or save as a note) for permanent grounded memory.
2. Start a fresh chat, attach the Notebook (or paste the block), and continue at full speed with zero drift.
