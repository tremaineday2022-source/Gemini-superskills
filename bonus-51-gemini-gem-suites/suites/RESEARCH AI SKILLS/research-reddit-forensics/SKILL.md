---
name: research-reddit-forensics
description: Precision Reddit research and comment forensics that separates real technical explanations, verified lived experience, and corrective counter-comments from human banter, jokes, sarcasm, inside memes, heated arguments, outdated advice, stealth marketing/astroturfing, and false information. Use whenever mining Reddit threads for accurate, fast, reliable insights on any topic.
---

# Reddit Research & Comment Forensics Mastery

Reddit is one of the highest-signal sources on the internet for real-world human experience, troubleshooting, product flaws, niche hobbies, and technical workarounds—**and** one of the easiest places for an AI to get misled by jokes, banter, confident misinformation, or stealth marketing. This skill gives any AI forensic precision when extracting truth from Reddit.

## 1. The 8-Category Reddit Comment Classifier

Never treat all upvoted Reddit comments equally! Classify every comment before letting it enter your findings (full examples in `references/reddit-comment-classification-guide.md`):

| # | Category | Tell-Tale Signals | Research Action |
| :--- | :--- | :--- | :--- |
| **1** | **Verified Explanation / Domain Expertise** | Explains *mechanism/why*, cites exact versions/specs/docs/measurements, mentions edge cases, nuanced trade-offs, verified subreddit flair (`Mod`, `Verified Physician`, `Dev`). | **HIGH SIGNAL** — Extract & cross-check key facts against primary docs. |
| **2** | **First-Hand Lived Experience** | Specific timeline, concrete workflow, exact failure symptom, photos/benchmarks, admits both pros and cons. | **MEDIUM SIGNAL** — Log & triangulate (`N ≥ 3` independent users = strong pattern). |
| **3** | **Corrective Counter-Comment (The Hidden Gold)** | Reply under a highly upvoted post/comment starting with *"Actually..." / "Important caveat..." / "OP is slightly off because..."* backed by receipts/links. Often has fewer upvotes only because it arrived later! | **CRITICAL HIGH SIGNAL** — Always inspect replies beneath top comments before accepting the top comment! |
| **4** | **Human Banter, Jokes, Sarcasm & Meme Chains** | Pun cascades, pop-culture quotes, exaggerated absurdity (*"just threaten the AI with losing its job!"*, *"delete system32"*), deadpan irony (often **without `/s`**!), playful teasing, off-topic storytelling. | **ZERO FACTUAL WEIGHT** — Recognize as human social humor and exclude completely from factual claims. |
| **5** | **Heated Arguments / Tribal Flame Wars** | Ad hominem attacks, brand fanaticism (*"X is pure garbage, only idiots use Y"*), dogmatic absolutes, cherry-picked gotchas, downvoted dogpiles. | **STRIP THE HEAT** — Ignore emotional insults; extract *only* concrete technical trade-offs if backed by specifics. |
| **6** | **Confident Misinformation & Outdated Advice** | Smoothly written wrong answer upvoted early via bandwagon effect; missing specifics; advice from `2–5` years ago broken by newer updates/patches/laws. | **REJECT / DATE-CHECK** — Check thread timestamp & verify against current primary sources. |
| **7** | **Stealth Marketing, Astroturfing & Shills** | Unnaturally glowing praise of a niche product, suspiciously timed *"I switched to [Brand] and it solved everything!"*, brand-new/promotional account pattern, replies calling out *"stealth ad"* / *"bot account"*. | **FLAG & DISCARD** — Never treat promotional astroturfing as organic user consensus. |
| **8** | **Bot / AI-Slop Comments** | Generic 3-bullet summary restating OP's question with zero personal experience or specific details. | **DISCARD** — Adds zero information. |

## 2. Fast, High-Precision Reddit Search Workflow

1. **Target Specialist Subreddits Over Mega-Subs**:
   - Prefer narrow practitioner communities (`r/LocalLLaMA`, `r/SillyTavernAI`, `r/BuyItForLife`, `r/AskHistorians`, `r/sysadmin`, `r/MechanicalKeyboards`) over huge general subs where jokes dominate top votes.
2. **Use Precision Queries**:
   - `site:reddit.com/r/<sub1> OR site:reddit.com/r/<sub2> "<exact concept>" (fix OR benchmark OR issue OR guide) (2025 OR 2026)`
   - Run a **counter-query** (`problems OR regret OR issues OR "switched away from"`) to defeat honeymoon/fanboy bias!
3. **Read Threads Like a Forensic Analyst (Not Top-to-Bottom Blindly)**:
   - Check the **post date** first (is the info still valid?).
   - Check **OP's `EDIT:` updates** (OP often reports what actually worked!).
   - Read **top 2–3 substantive comments** AND their **immediate counter-replies** (skip nested joke/meme branches instantly!).
   - Watch for **subreddit bias** (every hobby sub has blind spots: enthusiast subs hate budget gear; brand subs defend flaws; support subs over-index on broken units because happy owners rarely post).

## 3. Distinguishing Sarcasm & Banter Without `/s`

Ask 3 rapid sanity checks whenever a Reddit comment sounds surprising, extreme, or overly dramatic:
1. **Absurdity / Tone Check**: Does it use hyperbole, comedic escalation, or deadpan exaggeration? (If yes → likely satire/banter!)
2. **Thread Context Check**: Is it nested inside a joke chain or riffing on a pun/typo in the parent comment?
3. **Corroboration Check**: Does *any* serious technical comment or external source support the claim? Never cite a single witty Reddit comment as fact!

## 4. Bundled Research Triage Tool

Use `scripts/research_triage_helper.py` (zero-dependency Python 3) to analyze saved Reddit/web research notes, automatically flag banter/shill/uncited-wiki/Pinterest-aggregator risks, deduplicate links, and output a structured `EVIDENCE_MATRIX.md`.

Consult `references/reddit-comment-classification-guide.md` for concrete examples of every comment type and subreddit reliability archetypes.
