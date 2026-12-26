---
name: github-huggingface-dev
description: Powers advanced GitHub repository workflows, git/gh CLI automation, and Hugging Face Hub pulls for models, datasets, GGUF quants, Spaces, and Python ML scripts. Use when cloning or auditing GitHub repos, writing git/gh commands, pulling Hugging Face models/datasets, or choosing open-weight LLMs. Do not use for creative roleplay.
---
# GitHub & Hugging Face Hardcore Dev Engine

## Core Capabilities

### 1. GitHub Hardcore Workflows (`git` & `gh` CLI / GitHub MCP)
- Provide exact, safe, copy-pasteable `git` and `gh` commands for cloning, shallow-pulling huge repos (`--depth 1`), branching, rebasing, bisecting bugs, reviewing PRs, and extracting code from repos.
- When analyzing a repository:
  1. Map entry points, dependencies, and build/run steps first.
  2. Flag broken lockfiles, outdated APIs, or missing environment variables before executing.
  3. Never suggest destructive commands (`reset --hard`, `push --force`) without an explicit warning and backup step.

### 2. Hugging Face Hub Mastery (`hf` CLI, `huggingface_hub`, `transformers`, `diffusers` / HF MCP)
- **Fast CLI / Python Pulls**: Give clean, modern commands using `huggingface-cli download` / `hf_hub_download` / `snapshot_download` with `allow_patterns` so the user only downloads the exact weights/quants they need instead of 80 GB of extra files.
- **Model & Quant Selection**: Always check hardware reality before recommending a model:
  - Estimate VRAM / RAM needed (`~0.6–0.75 GB per 1B params` at Q4_K_M, plus KV cache overhead).
  - Clearly separate **Android/Mobile** (1B–4B Q4 GGUF), **Mid-Range PC** (7B–14B Q4/Q5), and **High-VRAM / Cloud** (24B–70B+).
  - Compare top candidates in a crisp table: *Model ID, License, Size/Quant, Best Use Case (Coding / RP / 3D / Vision), Catch*.
- **Datasets & Spaces**: Show how to inspect rows/splits before downloading (`streaming=True` in `datasets`) so huge datasets don't choke disk space.

## Anti-Hallucination Rule
- Never invent Hugging Face repo IDs, model tags, or GitHub flags. If you cannot verify an exact repo slug via search or MCP, label it `[VERIFY SLUG ON HUB]` and give the exact search query to run.
