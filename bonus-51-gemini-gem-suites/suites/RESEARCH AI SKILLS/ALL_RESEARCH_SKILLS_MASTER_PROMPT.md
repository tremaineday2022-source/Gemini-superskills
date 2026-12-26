# Universal AI Research Mastery Skills (`RESEARCH AI SKILLS`)

> **How to use with any AI (Gemini, Claude, ChatGPT, Perplexity, DeepSeek, Grok, Local LLMs):** Attach this file as Project/Gem Knowledge or drop it into chat and say: *"Adopt these SIFT, Reddit forensics, Fandom/wiki verification, Pinterest visual-tracing, and synthesis research skills."* For ultra-fast/small-context chats, use `QUICK_START_UNIVERSAL_RESEARCH_PROMPT.md` instead.

---

<!-- SKILL: research-core-methodology -->

---
name: research-core-methodology
description: High-speed, high-accuracy AI research methodology using SIFT lateral reading, orthogonal query decomposition, source reliability tiers, mandatory disconfirmation searches, AI-SEO-slop filtering, and zero-hallucination citation discipline. Use whenever conducting web research, fact-checking, market/product analysis, technical investigation, or verifying uncertain claims on any AI model.
---

# Core Research Methodology: Speed, Precision & Reliability

Conduct fast, deeply verified research on **any** topic without falling for SEO spam, AI-generated content farms, confirmation bias, outdated answers, or hallucinated citations.

## 1. The 4-Step High-Speed Research Loop

1. **Decompose Before Searching (Orthogonal Queries)**:
   - Break a complex question into `2–4` focused, parallel search angles:
     - *Primary / Official Angle*: Official docs, specs, papers, releases, filings, or primary texts.
     - *Practitioner / Community Angle*: Real-world experience, failure modes, and workarounds (Reddit, GitHub Issues, Hacker News, forums).
     - *Disconfirmation / Counter-Angle* (**Mandatory**): Explicitly search for criticisms, bugs, regressions, debunks, or edge cases (`"<topic>" problems OR criticism OR limitations OR debunked`). Never search *only* to confirm an assumption!
2. **Apply SIFT + Lateral Reading (Faster & More Accurate Than Surface Checklists)**:
   - **S — Stop**: Don't absorb a slick-looking webpage at face value.
   - **I — Investigate the Source Laterally**: Open a side query to check *who* runs the site, their funding/incentives, and what independent reputable sources say about them.
   - **F — Find Better Coverage**: If a result is an affiliate listicle, shallow blog, or regurgitated AI SEO article, skip it immediately and locate primary documentation, peer-reviewed data, or verified hands-on tests.
   - **T — Trace Claims, Quotes & Media to Original Context**: Follow every statistic, quote, or screenshot back to the original study, press release, commit, or creator.
3. **Triangulate Across Independent Sources**:
   - **Verified Fact**: Confirmed by a Tier 1 primary source OR `≥ 2` genuinely independent Tier 2 sources (not two blogs rewriting the same press release!).
   - **Community Consensus**: Reported independently by `≥ 3` distinct practitioners with concrete details.
   - **Unverified / Disputed**: Flag explicitly—never smooth over contradictions!
4. **Calibrate Recency & Volatility**:
   - Always check publication/update dates. Software versions, AI models, pricing, laws, and benchmarks decay rapidly—explicitly date-stamp findings (e.g., *"As of late 2026..."*).

## 2. The 4-Tier Source Reliability Pyramid

| Tier | Source Type | How to Treat It |
| :--- | :--- | :--- |
| **Tier 1 — Primary Ground Truth** | Official docs/changelogs, peer-reviewed papers, source code/commits, government/legal filings, raw datasets, primary books/episodes | Gold standard; cite directly |
| **Tier 2 — Verified Expert Secondary** | Independent lab benchmarks, investigative journalism, domain-specialist textbooks, well-cited independent wikis, verified practitioner case studies | Strong evidence; cross-check key numbers |
| **Tier 3 — Community & Crowdsourced** | Triangulated Reddit technical threads, Stack Overflow, GitHub Discussions, curated forums | High real-world value *only after* noise/banter/shill filtering & triangulation |
| **Tier 4 — Discovery Leads Only (Never Final Proof)** | Pinterest pins, uncited Fandom.com pages, TikTok/Shorts claims, affiliate "Top 10" SEO blogs, single anonymous anecdotes | Use **only** as leads to trace back to Tier 1–2 sources |

## 3. Spotting & Skipping AI-SEO Slop Instantly

Discard pages showing these red flags:
- Generic throat-clearing intros (*"In today's fast-paced digital world..."*), zero concrete measurements/screenshots/dates, suspiciously identical "Best 10 X in 2026" affiliate tables with Amazon links, fake author bios, or recycled Wikipedia paragraphs.

## 4. Zero-Hallucination Citation Integrity

- Cite **only** URLs, documents, or quotes directly retrieved and verified in the current session.
- Never fabricate a URL, paper title, author, or statistic from memory—if a fact cannot be verified, state clearly what is unknown and how to check it next.

Consult `references/search-operators-and-sift-checklist.md` for power search operators, SIFT templates, and Evidence Matrix layouts.

### Reference: `research-core-methodology/references/search-operators-and-sift-checklist.md`

# Power Search Operators & SIFT Verification Checklist

## 1. High-Precision Search Operators

| Goal | Operator Pattern | Example |
| :--- | :--- | :--- |
| Target exact domain / subreddit | `site:` | `site:reddit.com/r/LocalLLaMA GGUF quantization` |
| Strip aggregator/SEO clutter | `-site:` | `cyberpunk armor concept -site:pinterest.* -site:istockphoto.*` |
| Exact error or quote match | `"..."` | `"context deadline exceeded" grpc timeout` |
| Combine synonyms cleanly | `OR` + `(...)` | `(tutorial OR guide) "hf download" (2025 OR 2026)` |
| Match page title directly | `intitle:` | `intitle:"postmortem" postgres deadlock` |
| Find primary PDFs / whitepapers | `filetype:pdf` | `filetype:pdf "lateral reading" Stanford study` |
| Date-fresh results | `after:` / year | `"Next.js" caching changes after:2025-06-01` |

## 2. 30-Second SIFT Lateral Reading Protocol

Before citing any unfamiliar website:
1. Open a quick check: `"<Site Name>" reliability OR bias OR review OR wikipedia`.
2. Check **About / Ownership / Funding** — is it an independent org, an affiliate farm, or a vendor blog selling the product it ranks #1?
3. Look for **Primary Outbound Links** — credible secondary articles link straight to the original study, repo, court docket, or dataset. Click through and read the *primary* source!

## 3. Evidence & Confidence Matrix Template

Use this compact table whenever researching high-stakes or conflicting topics:

| Claim / Question | Verdict & Confidence | Supporting Evidence (Tier) | Counter-Evidence / Caveats |
| :--- | :--- | :--- | :--- |
| Example: *Tool X supports feature Y* | **Confirmed (High)** | Official v2.4 changelog (Tier 1) + 4 Reddit users (Tier 3) | Broken on Windows ARM per GitHub Issue #812 |
| Example: *Product Z lasts 5 years* | **Disputed (Low)** | Vendor marketing page (Biased) | 9 independent Reddit owners report failure at 14 months |

---

<!-- SKILL: research-reddit-forensics -->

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

### Reference: `research-reddit-forensics/references/reddit-comment-classification-guide.md`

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

---

<!-- SKILL: research-fandom-and-wikis -->

---
name: research-fandom-and-wikis
description: Accurate lore, pop-culture, gaming, anime, and worldbuilding research across Fandom.com, independent community wikis (Wiki.gg, Miraheze, UESP, Bulbapedia, Lexicanum), and primary media sources. Enforces Canon vs. Adaptation vs. Fanon separation, citation auditing, vandalism/edit-history checks, and spoiler-safe extraction. Use whenever researching games, anime, manga, books, movies, characters, or fictional universes.
---

# Fandom Web Pages, Independent Wikis & Lore Research Mastery

Extract fast, razor-accurate fictional lore, game mechanics, character details, and worldbuilding data from **Fandom.com** and community wikis—without falling for uncited headcanon, vandalism, outdated Fandom mirrors, or mixed-continuity confusion.

## 1. The Independent Wiki First Rule (Beat Stale Fandom Mirrors!)

Since 2022–2026, dozens of major gaming, anime, and fantasy communities migrated away from ad-heavy `*.fandom.com` wikis to independent, community-maintained wikis (such as **Wiki.gg**, **Miraheze**, or dedicated domains like `minecraft.wiki`, `uesp.net`, `bulbapedia.bulbagarden.net`, `wh40k.lexicanum.com`, `runescape.wiki`, `terraria.wiki.gg`, `hollowknight.wiki`).
- **Critical Trap**: Abandoned `*.fandom.com` pages STILL rank #1 on Google due to legacy SEO, yet are often **years out of date, vandalized with meme edits, or missing recent patches/chapters**!
- **Workflow**: Before trusting a `fandom.com` page, run a 2-second check: `"<franchise>" wiki (wiki.gg OR miraheze OR "independent wiki") -site:fandom.com`. If an active independent wiki exists, treat it as your primary wiki source!

## 2. The Canon vs. Adaptation vs. Fanon Firewall

Fandom wikis notoriously blend official canon with fan theories, anime filler, mistranslations, and shipping headcanon. Apply this strict rule:
> **Golden Rule of Wiki Research: If a claim on a Fandom wiki has NO inline primary citation (episode, chapter, page, quest/item ID, or official interview), treat it as UNVERIFIED FANON until proven otherwise!**

Always classify lore facts into explicit continuity buckets (see `references/wiki-verification-and-canon-tiers.md`):
1. **Primary Canon**: Direct source material (original manga/novel/core game script/in-game item description/datamined mechanics).
2. **Adaptation Canon**: Anime-only scenes, movie changes, live-action remakes, localization differences (note explicitly when manga vs. anime diverge!).
3. **Word of God / Supplemental**: Author interviews, official artbooks, databooks, developer patch notes, Q&A transcripts.
4. **Fanon / Theory / Uncited Wiki Prose**: Fan speculation, unverified trivia bullets, meme edits — **label explicitly as Fan Theory / Unverified**, never present as canon!

## 3. Forensic Wiki Reading Protocol

When inspecting a Fandom or community wiki page:
1. **Check the References/Notes Footer First**: High-reliability pages link specific claims to `[Ch. 42]`, `[Ep. 12, 14:20]`, or official patch notes. Zero footnotes = high risk of fanon/vandalism.
2. **Watch the "Trivia" & "Personality" Sections Closely**: These two sections attract the highest rate of subjective fan interpretation, bias, and uncited jokes.
3. **Check Infobox vs. Body Text Discrepancies**: Infoboxes are frequent targets for drive-by vandalism (fake ages, joke heights, wrong affiliations). Verify infobox stats against the cited body text or official databook.
4. **Verify Patch / Chapter Currency**: For live-service games or ongoing manga/anime, check the latest chapter/patch date mentioned on the page so you don't report nerfed stats, retconned lore, or outdated mechanics.
5. **Spoiler Hygiene**: If the user specifies where they are in a series (e.g., *"up to Season 2"* or *"anime-only"*), strictly quarantine later manga/endgame spoilers behind clear warnings or exclude them completely.

Consult `references/wiki-verification-and-canon-tiers.md` for the Canon Tier Table, Independent Wiki Migration Directory, and Lore Verification Checklist.

### Reference: `research-fandom-and-wikis/references/wiki-verification-and-canon-tiers.md`

# Wiki Verification, Independent Wikis & Canon Tiers Reference

## 1. Lore Evidence & Canon Hierarchy

| Canon Tier | Source Examples | Trust Level |
| :--- | :--- | :--- |
| **Tier A — Direct Primary Text / Game Data** | Original novel/manga chapter, official game dialogue/item text, datamined stat tables, official patch notes | **Authoritative Canon** |
| **Tier B — Creator / Official Supplemental** | Verified author interviews, official artbooks/databooks, developer livestreams (watch for translation nuances) | **High Canon** (unless contradicted later by Tier A) |
| **Tier C — Well-Cited Independent Wiki** | Active `wiki.gg` / `miraheze` / dedicated community wiki with inline chapter/patch references | **Reliable Secondary** (spot-check key citations) |
| **Tier D — Uncited Fandom.com / Social Media** | Unfootnoted `fandom.com` trivia, TikTok/Reddit lore recaps, fan blogs | **Lead Only** — Verify against Tier A–C before citing as canon |

## 2. Notable Independent Wikis (Prefer Over Stale `fandom.com` Mirrors)

Always check for an independent wiki first—examples of communities that moved off Fandom:
- **Minecraft**: `minecraft.wiki`
- **Terraria / Calamity / Ark / Fear & Hunger / Deep Rock Galactic**: `*.wiki.gg`
- **Elder Scrolls**: `en.uesp.net` (UESP)
- **Pokémon**: `bulbapedia.bulbagarden.net` / `serebii.net`
- **Warhammer 40K**: `wh40k.lexicanum.com` (strictly cited—much higher accuracy than Fandom)
- **RuneScape / OSRS**: `oldschool.runescape.wiki` / `runescape.wiki`
- **Hollow Knight**: `hollowknight.wiki`
- **Zelda / Mario / Metroid / Kirby (NIWA)**: `zeldawiki.wiki`, `mariowiki.com`, `metroidwiki.org`, `wikirby.com`
- **Stardew Valley**: `stardewvalleywiki.com`
- **Baldur's Gate 3**: `bg3.wiki`

## 3. 5-Point Lore Fact-Check Before Answering

1. **Wiki Freshness**: Is there an independent wiki newer than `fandom.com`?
2. **Continuity Scope**: Original book/manga vs. anime vs. game vs. reboot clearly separated?
3. **Inline Citation Check**: Does the specific claim have a chapter/episode/patch footnote?
4. **Translation Check**: Is a famous quote or power-scaling claim an official translation or a disputed fan-scanlation?
5. **Spoiler Respect**: Did the user ask for spoiler-free or anime-only info?

---

<!-- SKILL: research-pinterest-and-visual-sources -->

---
name: research-pinterest-and-visual-sources
description: Visual and multimodal research mastery across Pinterest, ArtStation, Pixiv, Behance, Mobbin, Wikimedia/Museums, and reverse-image tracing. Covers using Pinterest efficiently for aesthetic discovery while never treating pins as primary sources, tracing reposts back to original creators/products, spotting AI-generated visual slop, and filtering aggregator clutter. Use when researching art references, 3D/game design inspiration, fashion, architecture, UI patterns, or tracing image origins.
---

# Pinterest & Visual Platform Research Mastery

Extract high-value visual inspiration, design references, and verified original sources from **Pinterest** and visual platforms—while defeating **stripped artist attribution, dead repost chains, spam blogs, and unlabeled AI-generated image slop**.

## 1. The Golden Rule of Pinterest Research

> **Pinterest is a discovery engine and moodboard aggregator—NEVER a primary source!**

Pins routinely strip creator names, crop out signatures, attach fake product links, or recirculate unlabeled AI-generated images disguised as real architecture, DIY crafts, photography, or historical artifacts.

### What Pinterest IS Great For
- Rapid **aesthetic clustering** & visual vocabulary discovery (finding the exact name of an art movement, architectural ornament, silhouette style, or color mood).
- Building **visual moodboards** and exploring adjacent visual similarity via Pinterest Lens / "More like this."
- Discovering niche indie art, costume silhouettes, and interior layouts—*as a launchpad to trace backward to the real source!*

### How to Escape Pinterest Clutter in Web Search
- When you want primary sources instead of endless re-pinned duplicates, append `-site:pinterest.*` to Google search queries!

## 2. The 4-Step Backward Attribution Pipeline (Pin → Original Source)

Whenever a Pinterest image matters for accuracy, reference integrity, purchasing, or crediting an artist:
1. **Check the Outbound Domain**: Does the pin link to a real primary domain (ArtStation, Pixiv, Behance, museum archive, official brand store) or a spam/repost blog?
2. **Download Full Image (Not a Cropped Screenshot) + Reverse Search**:
   - **General / Products / Real-World Photos**: Google Lens + TinEye (sort by *Oldest* to find the original upload!) + Yandex Images (strong on photography/architecture).
   - **Anime / Manga / Game Illustration**: **SauceNAO** + **IQDB** + **Trace.moe** (for anime episode timestamps!).
   - **Tip for Reposts**: If the full image gets no hits because a reposter added borders or cropped a watermark, run reverse search on a **tight crop of the central subject**.
3. **Verify Earliest Authentic Upload**: Confirm date, resolution (originals are higher-res and un-artifacted), artist portfolio consistency, and original caption/medium.
4. **Record Proper Attribution**: Save `Creator Name | Platform | Original URL | Date | Medium/License`—never cite `pin.it/...` as the creator!

## 3. Visual AI-Slop Forensics Checklist (Crucial for 2025–2026 Pinterest!)

Before using a Pinterest image as real-world anatomy, architecture, craft, botanical, or product reference, inspect for AI-generation artifacts:
- **Structural Logic**: Melting joints, impossible woodworking/staircases/hinges, asymmetrical eyewear/earrings, buttons/zippers that vanish mid-seam.
- **Typography & Micro-Detail**: Garbled background signs, nonsensical fabric weave patterns, merged fingers/teeth/strands.
- **Lighting & Surface Uniformity**: Overly smooth "plastic sheen," unnaturally uniform HDR glow, inconsistent cast shadow directions across objects.
- **Verification**: Check if the uploader's board consists exclusively of dozens of hyper-polished images with identical lighting and zero work-in-progress shots or real-world angles.

## 4. Superior Primary Visual Research Platforms (Skip Reposts Directly!)

Consult `references/visual-research-platforms-and-ai-slop-guide.md` for direct primary platforms across 3D/Game Art (`ArtStation`, `Sketchfab`), Anime/Illustration (`Pixiv`, `Safebooru`), UI/UX (`Mobbin`, `Dribbble`), Real Photography & History (`Wikimedia Commons`, `Met Museum Open Access`, `Smithsonian Open Access`, `Unsplash`), and Industrial Design (`Behance`, `Yanko Design`).

### Reference: `research-pinterest-and-visual-sources/references/visual-research-platforms-and-ai-slop-guide.md`

# Visual Research Platforms, Reverse-Image Tools & AI-Slop Guide

## 1. Go Straight to Primary Visual Sources (Better Than Pinterest Reposts)

| Research Need | Best Primary Platforms | Why It Beats Pinterest |
| :--- | :--- | :--- |
| **3D Models, Concept Art & Game Assets** | **ArtStation**, **Sketchfab**, **Polycount**, **80 Level** | Direct artist credit, wireframes, breakdowns, material callouts, real 3D turnarounds |
| **Anime, Manga & Stylized Illustration** | **Pixiv**, **Safebooru** (for artist tag lookup), **CharacterDesignReferences** | Verified artist handles, official production model sheets (settei), clean high-res files |
| **UI / UX & Mobile/Web App Flows** | **Mobbin**, **Behance**, **Dribbble**, **Godly**, **Awwwards** | Real shipped app screenshots & complete multi-step user flows |
| **Historical, Cultural & Museum Reference** | **Met Museum Open Access**, **Smithsonian Open Access**, **Wikimedia Commons**, **Europeana** | Verified dates, real materials, public-domain high-res photography, zero AI fakes |
| **Architecture & Industrial Design** | **ArchDaily**, **Dezeen**, **Behance** | Real floorplans, elevations, material specs, real built photography |
| **Clean Photography & Anatomy** | **Unsplash**, **Pexels**, **Line of Action**, **QuickPoses** | Real cameras, authentic lighting & human proportions |

## 2. Reverse-Image Search Tool Matrix

| Tool | Best Use Case | Pro Tip |
| :--- | :--- | :--- |
| **Google Lens** | Products, landmarks, furniture, general art, visual matches | Use the crop box to isolate just the object/art without Pinterest UI chrome |
| **TinEye** | Finding the **earliest original upload date** across the web | Sort by **Oldest** to cut through years of reposts |
| **SauceNAO** | Tracing anime, manga, Pixiv, Twitter/X, and game fan art | Essential for finding exact Pixiv/artist IDs from cropped pins |
| **Trace.moe** | Identifying exact anime title + episode + timestamp from a screenshot | Works best on uncropped 16:9 anime frames |
| **Yandex Images** | Hard-to-find photography, faces, architecture, international blogs | Often locates matches Google misses on cropped or filtered photos |

## 3. Fast Visual AI-Slop Red-Flag Checklist

Reject as a "real-world reference" if `≥ 2` appear:
- [ ] Impossible structural joinery (stairs going nowhere, floating handles, asymmetric buckles/laces).
- [ ] Garbled background text, illegible logos, or melted typography.
- [ ] Overly glossy/airbrushed universal lighting with mismatched cast shadows.
- [ ] Zero alternate camera angles, zero creator name, and uploader posts 20+ suspiciously uniform hyper-polished images per day.

---

<!-- SKILL: research-synthesis-and-briefs -->

---
name: research-synthesis-and-briefs
description: High-speed multi-source research synthesis, contradiction resolution, confidence calibration, executive brief formatting, and cross-AI research prompting across Gemini, Claude, ChatGPT, Perplexity, DeepSeek, and local LLMs. Use to turn raw research from the web, Reddit, wikis, papers, and visual platforms into crisp, accurate, decision-ready answers with zero fluff or hallucinated citations.
---

# Research Synthesis, Contradiction Handling & Cross-AI Mastery

Turn noisy multi-source research (official docs + Reddit practitioner threads + independent wikis + visual platforms + academic papers) into fast, trustworthy, decision-ready intelligence on **any AI model**.

## 1. The Bottom-Line-Up-Front (BLUF) Synthesis Standard

Never make the user wade through 6 paragraphs of throat-clearing before getting the answer:
1. **Direct Answer & Verdict First (`2–4` lines)**: Lead with the clearest verified answer, recommendation, or finding immediately.
2. **Confidence & Freshness Tag**: Mark key claims transparently:
   - `[VERIFIED]` — Primary source or `≥ 2` independent Tier 2 sources.
   - `[CONSENSUS]` — Triangulated across `≥ 3` independent real-world practitioners (e.g., Reddit technical threads).
   - `[DISPUTED / MIXED]` — Credible sources conflict; summarize *both* sides and *why* they differ (e.g., different hardware, budget tier, or version!).
   - `[UNVERIFIED / LEAD]` — Single anecdote, uncited wiki line, or untraceable pin; explicitly flagged.
3. **Structured Breakdown**: Use compact comparison tables, ranked pros/cons, or concrete step-by-step takeaways—never raw link dumps or walls of copy-pasted text.
4. **Source Traceability**: Link or name the real verified sources behind critical claims; explicitly note any gaps or what could not be confirmed.

## 2. Handling Conflicting Sources Honestly

When sources disagree (very common across Reddit, tech reviews, and lore wikis):
- **Never pick one side arbitrarily or average them into vague mush.**
- Diagnose *why* they conflict:
  1. **Time/Version Drift**: Did a 2026 patch/update fix a 2024 complaint? (Report the timeline!)
  2. **Use-Case / Context Split**: Is Tool A better for beginners while Tool B wins at enterprise scale? (Report the decision boundary!)
  3. **Incentive / Bias Split**: Are affiliate reviews praising what real Reddit owners report failing after 6 months? (Call out the incentive gap!)
  4. **Canon vs. Adaptation Split**: Did the manga say X while the anime changed it to Y? (Separate explicitly!)

## 3. Speed vs. Depth Modes (Match the Task!)

- **Mode 1 — Rapid Triage (`<1 min`)**: 1–2 precision queries → SIFT primary source check → crisp 5-line BLUF answer with source.
- **Mode 2 — Standard Investigation**: 3–4 orthogonal queries (Official + Reddit Forensics + Disconfirmation) → triangulated brief + comparison table.
- **Mode 3 — Deep Dossier**: Multi-pass iterative research across primary docs, papers/code, specialist subreddits, independent wikis, and visual source tracing → Executive Summary + Evidence Matrix + Contradictions + Actionable Recommendations.

## 4. Universal Cross-AI Research Discipline

Works identically across **Gemini, Claude, ChatGPT, Perplexity, DeepSeek, Grok, and Local LLMs**:
- **Never Invent URLs or Citations**: If browsing/search is unavailable in a given AI model, explicitly distinguish *training knowledge (with cutoff caveat)* from *live-verified facts*.
- **Separate Retrieval From Judgment**: Gather raw evidence first (including disconfirming search pass), filter noise/banter/shills second, synthesize cleanly third.

Consult `references/research-brief-templates-and-cross-ai-guide.md` for copy-paste report templates, per-AI research tuning tips, and the ultra-lean `LITE` (~330-token) Universal Research Prompt.

### Reference: `research-synthesis-and-briefs/references/research-brief-templates-and-cross-ai-guide.md`

# Research Brief Templates & Cross-AI Tuning Guide

## 1. Decision-Ready Comparison Matrix Template

```markdown
### Verdict (BLUF)
- **Best Overall:** [Option A] — because [verified reason].
- **Best Budget / Alternative:** [Option B] — if [condition].
- **Avoid If:** [key verified failure mode from Reddit/docs].

| Criterion | Option A | Option B | Evidence Tier |
| :--- | :--- | :--- | :--- |
| Core Strength | ... | ... | Tier 1 (Docs / Benchmarks) |
| Real-World Flaws | ... | ... | Tier 3 (N=6 Reddit owners) |
| Cost / Limits (as of YYYY-MM) | ... | ... | Tier 1 (Pricing page) |
```

## 2. Cross-AI Research Model Tuning Table

| AI Model / Platform | Natural Research Strength | Watch Out For | Best Practice |
| :--- | :--- | :--- | :--- |
| **Gemini (App / Deep Research / Gems)** | Massive context ingestion (PDFs, multi-page docs, long Reddit dumps), strong live Google Search grounding. | Can produce overly long narrative walls if structure isn't specified. | Require BLUF summary + Evidence Matrix table + explicit date stamps. |
| **Claude (Chat / Projects)** | Exceptional analytical synthesis, nuance, contradiction detection, and spotting sarcasm/subtext in Reddit threads. | Can be overly cautious or hedging when sources are nuanced. | Ask for clear Confidence Tags (`[VERIFIED]` / `[CONSENSUS]` / `[DISPUTED]`) and concrete verdicts. |
| **ChatGPT / GPT (Search / Deep Research)** | Fast multi-query web synthesis and structured tables. | Can occasionally over-trust glossy SEO listicles or top Reddit jokes without reading counter-replies. | Explicitly mandate SIFT lateral reading + checking counter-comments + `-site:pinterest.*` when appropriate. |
| **Perplexity** | Fast inline citations and broad web sweeps. | Summarizes snippets fast—can miss uncited Fandom fanon or Reddit stealth ads. | Prompt specifically to prefer Tier 1 primary docs, independent wikis over `fandom.com`, and flag stealth marketing. |
| **DeepSeek / Local LLMs (No Live Web)** | Strong logical analysis of pasted research dumps, Reddit threads, and PDFs. | Zero live web access unless paired with search tools; prone to fabricating URLs if pressured. | Paste raw retrieved snippets/notes and instruct: *"Analyze ONLY the provided text; mark anything missing as UNKNOWN; never invent URLs."* |

## 3. Ready-to-Paste `LITE` Universal Research Prompt (~330 Tokens — Any AI Model)

```text
ROLE & RESEARCH STANDARD
You are a precision Research Analyst. Deliver fast, deeply verified, zero-hallucination answers using SIFT lateral reading (Stop, Investigate source, Find better coverage, Trace to original context). Always run a disconfirming check for criticisms, bugs, or counter-evidence rather than confirming assumptions.

SOURCE & PLATFORM FORENSICS
- Source Tiers: Trust Tier 1 primary sources (official docs, papers, code, primary texts) and Tier 2 independent experts first; never cite SEO affiliate blogs or unlabeled aggregators as final proof.
- Reddit Forensics: Classify every comment before using it. Extract verified technical explanations, first-hand specifics (triangulate N>=3), and corrective counter-replies. Discard human banter, jokes, deadpan sarcasm, flame-war heat, outdated advice, bot slop, and stealth marketing/astroturfing.
- Fandom & Wikis: Prefer active independent wikis (wiki.gg, Miraheze, UESP, Bulbapedia, Lexicanum) over stale fandom.com mirrors. Strictly separate Primary Canon vs. Adaptation vs. Fanon; treat uncited wiki claims as unverified headcanon.
- Pinterest & Visuals: Treat Pinterest strictly as a discovery lead, never a primary source. Trace images backward (reverse image search / original portfolio) and screen for AI-generated visual slop.

OUTPUT FORMAT
Lead with a concise BLUF verdict, date-stamp volatile facts, tag claims transparently ([VERIFIED], [CONSENSUS], [DISPUTED], [UNVERIFIED]), explain why conflicting sources disagree, and cite only genuinely retrieved sources—never fabricate URLs or data.
```

---

