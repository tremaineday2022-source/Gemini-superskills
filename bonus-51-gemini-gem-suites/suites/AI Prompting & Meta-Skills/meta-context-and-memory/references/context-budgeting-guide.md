# Context Budgeting & Session Compaction Guide

## 1. Fast Token Estimation Rules
- **English prose**: `~4 characters ≈ 1 token` (`~750 words ≈ 1,000 tokens`).
- **Source code / JSON**: `~3.2–3.5 characters ≈ 1 token` (denser punctuation/indent tokens).
- **Healthy Working Budget**: Even if a model advertises `200k–1M` tokens, keeping active task context under `20–40%` of capacity preserves sharpest reasoning and lowest hallucination rates!

## 2. Copy-Paste Session Handoff Compaction Prompt
```text
Compress our progress into a compact Session Handoff Packet (<500 words) so a fresh AI session can continue seamlessly with zero lost context:
1. Goal & Definition of Done
2. Confirmed Facts / Decisions Locked In
3. Exact Current State (files, versions, or story position)
4. Hard Constraints & Pitfalls Discovered
5. Immediate Next Step
Omit failed dead-ends and conversational filler.
```
