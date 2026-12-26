---
name: coding-huggingface-ai-ml
description: Modern Hugging Face Hub and AI/ML engineering covering the hf CLI (auth, download, upload, repos, spaces, cache, jobs, endpoints), huggingface_hub Python API, transformers, datasets, peft (LoRA/QLoRA), trl (SFT/DPO/GRPO), diffusers, quantization (GGUF/AWQ/bitsandbytes), vLLM/llama.cpp/Ollama serving, Gradio/Streamlit/Docker Spaces, and GPU VRAM budgeting. Use when working with Hugging Face models, datasets, fine-tuning, open-weight LLM serving, or deploying AI Spaces.
---

# Hugging Face & Modern AI/ML Engineering Mastery

Build, fine-tune, evaluate, quantize, and deploy open-weight AI models, datasets, and interactive Spaces using current **2026 Hugging Face best practices**—avoiding deprecated tools, OOM crashes, license traps, and leaked tokens.

## 1. Modern Hugging Face Hub CLI (`hf`) & Token Hygiene

- **Use `hf` (NOT deprecated `huggingface-cli`)**:
  - `hf auth login` / `hf auth whoami` / `hf auth logout`
  - `hf download <repo_id> --local-dir ./model` (uses fast **hf-xet** transfers automatically—deprecated `hf_transfer` is no longer needed!)
  - `hf upload <repo_id> ./local_dir .` (resumable folder uploads)
  - `hf repos create <name> --repo-type model|dataset|space --private`
  - `hf cache ls` / `hf cache prune` (reclaim multi-GB model caches)
  - `hf spaces`, `hf endpoints`, `hf jobs` for managed apps, serving, and cloud training jobs.
- **License & Gating Audit FIRST**: Before downloading or shipping any model, inspect `model_info(repo_id)` and read its Model Card (`Apache-2.0` / `MIT` = commercial-safe; `CC-BY-NC` / research-only = cannot ship commercially).
- **Strict Token Security**: Never hardcode `hf_...` tokens in code, notebooks, or git. Use **fine-grained scoped tokens** (least privilege: `read` for downloads, `write` scoped only to target repos for uploads) via `hf auth login` or `HF_TOKEN` env var; set `HF_HOME` to relocate caches cleanly.

## 2. Choosing the Right Abstraction Ladder

Always start at the highest abstraction that fits your throughput, dropping down only when needed:
1. **`pipeline()`** (`transformers`): Best for rapid prototypes & `<100` samples; auto-handles tokenizer + pre/post-processing.
2. **`AutoTokenizer` + `AutoModelFor...` (`torch.inference_mode()`, `dtype=torch.bfloat16`, `device_map="auto"`)**: Production batched inference, custom chat templates (`tokenizer.apply_chat_template(...)`), Flash Attention 2 / SDPA.
3. **`datasets` (Apache Arrow)**: Zero-copy memory-mapped loading (`load_dataset(...)`) + `streaming=True` for massive TB-scale datasets without filling RAM/disk.
4. **Fine-Tuning (`peft` + `trl`)**:
   - Use **`SFTTrainer`** (`trl`) for instruction tuning (handles chat templates & assistant-only loss masking cleanly) and **`DPOTrainer` / `GRPOTrainer`** for alignment/reasoning tuning.
   - Use **LoRA (`bf16`)** or **QLoRA (`4-bit NF4` via `bitsandbytes`)** for models `>3B`; merge adapters for fast serving via `model.merge_and_unload()`.
   - Scale multi-GPU cleanly with `accelerate launch train.py` (FSDP / DeepSpeed).

## 3. Quantization, Serving & GPU VRAM Budgeting

- **Quick VRAM Rule of Thumb** (inference weights only—add `20–35%` for KV cache & activations):
  - `FP16 / BF16`: `~2 GB per 1B parameters` (8B model ≈ `16 GB` weights → fits comfortably on 24 GB GPU).
  - `INT8 / FP8`: `~1 GB per 1B parameters` (8B ≈ `8 GB`).
  - `4-bit (AWQ / GPTQ / Q4_K_M GGUF / NF4)`: `~0.55–0.65 GB per 1B parameters` (8B ≈ `5 GB`, 70B ≈ `40–45 GB`).
- **Serving Engines (Pick by Target)**:
  - **High-Throughput Production GPU API**: **vLLM** or **SGLang** (continuous batching, PagedAttention, OpenAI-compatible `/v1/chat/completions`, FP8/AWQ).
  - **Local Consumer GPU / CPU / Mac Apple Silicon**: **llama.cpp / Ollama / MLX** using **GGUF (`Q4_K_M`, `Q5_K_M`, `Q6_K`, `Q8_0`)**.
  - **Zero-Ops Managed Serving**: **Hugging Face Inference Endpoints** (autoscaling dedicated GPUs; remember free Spaces sleep when idle and are for demos, not production SLAs!).

## 4. Shipping Hugging Face Spaces (Gradio / Streamlit / Docker)

- Keep `README.md` YAML frontmatter clean (`sdk: gradio`, `sdk_version`, `app_file: app.py`, `hardware: cpu-basic|zero-a10g`).
- Use **ZeroGPU (`@spaces.GPU`)** for bursty community demos so models get dynamic A100/H200 GPU allocation without burning idle cost.
- Store secrets in Space Settings (`Secrets & Variables`)—never in repo files—and pin dependency versions in `requirements.txt` for reproducible builds.

Consult `references/huggingface-cli-and-training-recipes.md` for copy-paste `hf` CLI commands, VRAM sizing tables, QLoRA `SFTTrainer` template, and Gradio Space setup.
