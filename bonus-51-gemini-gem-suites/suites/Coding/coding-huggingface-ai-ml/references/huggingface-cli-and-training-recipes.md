# Hugging Face 2026 CLI, VRAM & Fine-Tuning Recipes

## 1. Modern `hf` CLI Quick Reference

```bash
# Authenticate safely (never hardcode tokens in source files)
hf auth login
hf auth whoami

# Download a full model or specific GGUF quant into a folder
hf download org/model-name --local-dir ./models/model-name
hf download org/model-GGUF --include "*Q4_K_M.gguf" --local-dir ./models

# Create repo & upload fine-tuned model / dataset / Space
hf repos create my-user/my-lora --repo-type model --private
hf upload my-user/my-lora ./output_dir .

# Manage disk cache
hf cache ls
hf cache prune
```

## 2. GPU VRAM Sizing Table (Inference vs. QLoRA Training)

| Model Size | BF16 Inference | 4-bit Inference (GGUF/AWQ) | QLoRA 4-bit Training (min VRAM) |
| :--- | :--- | :--- | :--- |
| **3B** | ~7 GB | ~2.5 GB | ~8 GB (fits RTX 3060/4060) |
| **7B – 8B** | ~18 GB | ~6 GB | ~12–16 GB (fits RTX 4060 Ti 16GB / T4) |
| **14B** | ~30 GB | ~10 GB | ~20–24 GB (fits RTX 3090/4090) |
| **32B** | ~68 GB | ~20 GB | ~36–48 GB (A6000 / L40S / A100-40/80) |
| **70B** | ~145 GB | ~42 GB | ~60–80 GB (A100/H100 80GB or 2×48GB) |

## 3. Minimal Production QLoRA Fine-Tuning Template (`trl` + `peft`)

```python
import torch
from datasets import load_dataset
from peft import LoraConfig
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
from trl import SFTConfig, SFTTrainer

MODEL_ID = "Qwen/Qwen2.5-7B-Instruct"  # Always check Model Card license first!

bnb = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_quant_type="nf4",
    bnb_4bit_compute_dtype=torch.bfloat16,
    bnb_4bit_use_double_quant=True,
)
tokenizer = AutoTokenizer.from_pretrained(MODEL_ID)
model = AutoModelForCausalLM.from_pretrained(
    MODEL_ID, quantization_config=bnb, device_map="auto"
)

peft_cfg = LoraConfig(
    r=16, lora_alpha=32, lora_dropout=0.05,
    target_modules="all-linear", task_type="CAUSAL_LM",
)
dataset = load_dataset("json", data_files="train.jsonl", split="train")

trainer = SFTTrainer(
    model=model,
    processing_class=tokenizer,
    train_dataset=dataset,
    peft_config=peft_cfg,
    args=SFTConfig(
        output_dir="./out-lora",
        per_device_train_batch_size=2,
        gradient_accumulation_steps=8,
        learning_rate=2e-4,
        num_train_epochs=2,
        bf16=True,
        logging_steps=10,
        save_strategy="epoch",
        push_to_hub=False,
    ),
)
trainer.train()
trainer.save_model("./out-lora/final")
```

## 4. Gradio Hugging Face Space Skeleton (`README.md` + `app.py`)

`README.md` top frontmatter:
```yaml
---
title: My AI App
emoji: 🚀
colorFrom: blue
colorTo: indigo
sdk: gradio
sdk_version: 5.0.0
app_file: app.py
pinned: false
---
```
Always keep model loading outside the request handler (global startup or cached singleton) and pass `HF_TOKEN` only via Space Secrets.
