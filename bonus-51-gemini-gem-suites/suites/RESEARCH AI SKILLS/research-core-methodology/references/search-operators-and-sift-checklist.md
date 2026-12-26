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
