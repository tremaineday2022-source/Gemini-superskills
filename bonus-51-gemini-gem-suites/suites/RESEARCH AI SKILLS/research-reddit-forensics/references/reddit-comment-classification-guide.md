# Reddit Comment Forensics & Signal Classification Guide

## 1. Real-World Examples: Signal vs. Noise on Reddit

### Banter / Deadpan Satire (NEVER Cite as Real Advice!)
- *Example*: `"3 pro tips to make your AI code like a god: threaten it that you'll lose your job, tell it you're coding medical life-support, and paste the prompt twice."`
- **Diagnosis**: Playful satire / parody of viral "prompt hacks."
- **Action**: Discard from factual methodology.

### Stealth Marketing / Astroturfing (FLAG & DISCARD!)
- *Example*: `"I had the exact same memory issue until I tried [ObscureApp.io] — totally solved everything with zero lag!"` followed by another user replying `"Mods, this is stealth advertising, check OP's post history."`
- **Diagnosis**: Covert self-promotion / astroturfing.
- **Action**: Ignore the plugged product; check whether *other* commenters' problem descriptions still offer useful diagnostic signal.

### Corrective Counter-Comment (HIGHEST VALUE — Never Skip!)
- *Example*: Top comment (800 upvotes, 14 hrs ago): `"Just disable X in settings, works great!"` → Reply (95 upvotes, 3 hrs ago): `"Careful — disabling X breaks TLS cert validation as of v4.2 (see GitHub Issue #1904). Instead, set Y=true."`
- **Diagnosis**: Early bandwagon upvote bias on top comment; late arrival holds the verified technical truth.
- **Action**: Prioritize the verified correction and confirm against Issue #1904.

### Tribal Argument / Flame War (Extract Mechanism, Drop Heat)
- *Example*: `"Only clowns use Framework A, Framework B destroys it in every way."` vs. `"Framework B's ecosystem is dead and its builds take 4 minutes."`
- **Diagnosis**: Emotional tribalism masking two real engineering questions (ecosystem health + build speed).
- **Action**: Strip insults; benchmark build speed and check actual release/download activity independently.

### Verified Practitioner Signal (GOLD STANDARD)
- *Example*: `"Tested on RTX 4090 (24GB), llama.cpp b4102, Q4_K_M vs Q6_K at 16k context: Q4_K_M uses 6.1GB VRAM at 98 tok/s with minor JSON drift; Q6_K uses 8.2GB at 76 tok/s and fixed our schema errors."`
- **Diagnosis**: Concrete hardware, version, methodology, numbers, and observed trade-off.
- **Action**: Extract as high-confidence practitioner evidence and triangulate with 2+ peers or benchmarks.

## 2. Subreddit Reliability Archetypes

| Archetype | Examples | Signal Profile | Caution Needed |
| :--- | :--- | :--- | :--- |
| **Strict Expert Moderation** | `r/AskHistorians`, `r/askscience`, `r/AskDocs` | Very high accuracy; uncited banter removed | Narrow scope; slower response cadence |
| **Practitioner / Technical** | `r/LocalLLaMA`, `r/SillyTavernAI`, `r/sysadmin`, `r/networking`, `r/blender` | Rich hands-on benchmarks, bug fixes, workarounds | Watch for fast-decaying older threads & stealth SaaS plugs |
| **Enthusiast / Consumer** | `r/BuyItForLife`, `r/headphones`, `r/buildapc` | Great longevity & defect reports | Enthusiast snobbery (may dismiss solid mid-range options) |
| **Brand / Support Subs** | `r/<ProductName>` | Fast discovery of real outages & common defects | Selection bias (angry/broken users overrepresented) OR fanboy defense |
| **General / Meme / Mainstream** | `r/AskReddit`, `r/funny`, `r/technology` | High joke/banter/bandwagon ratio | Poor for technical truth; heavy filtering required |
