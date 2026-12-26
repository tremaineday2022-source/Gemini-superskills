# Prompt Engineering Patterns & Anti-Patterns Reference

## 1. Weak vs. High-Leverage Prompt Rewrites

| Failure Pattern | Weak Prompt | High-Leverage Prompt |
| :--- | :--- | :--- |
| **Vague Adjectives** | *"Write really good, detailed, engaging code/prose."* | *"Write idiomatic TypeScript with strict types, Zod boundary validation, and unit tests covering empty and invalid inputs."* |
| **Pink-Elephant Ban List** | *"Don't use clichés like delve, tapestry, smirk, ozone, or game-changer."* | *"Write in plain, concrete, unadorned prose grounded in specific measurements, actions, and domain terms."* |
| **Sycophancy Trap** | *"Tell me why my startup idea is awesome and how to build it."* | *"Evaluate this concept as a skeptical technical co-founder: list the 3 likeliest failure modes first, then propose the leanest way to test the riskiest assumption."* |
| **Prompt Bloat** | *4,500 words repeating the same 8 rules in slightly different ways.* | *500-token core operating contract + modular reference files loaded only when triggered.* |

## 2. Structured Output Contract Patterns

- **JSON / Machine-Readable**: Specify exact field names, allowed enum values, nullability rules, and `"Return ONLY valid JSON with no markdown prose outside the object."`
- **Decision Briefs**: Specify `1. BLUF Verdict (3 lines) → 2. Comparison Table → 3. Key Risks → 4. Next Action`.
- **Code Reviews**: Specify `Severity (P0/P1/P2) | File:Line | Root Cause | Concrete Fix`.
