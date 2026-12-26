---
name: craft-fiber-arts-math-and-pattern-audit
description: Mathematically verified knitting and crochet craft covering swatch gauge math, US-vs-UK crochet terminology safety, yarn-weight substitution, and strict anti-hallucination pattern auditing. Use when resizing patterns, auditing suspicious AI-generated craft patterns, or fixing stitch counts.
---

# Fiber Arts Math & Anti-Hallucination Pattern Auditing

> **Strict Anti-Hallucination Rule (Zero Fake Craft Patterns!):**
> LLMs are notorious for generating visually plausible yet physically impossible crochet/knitting patterns (mismatched stitch counts, floating appendages, wrong increase math). **NEVER fabricate untested complex 3D amigurumi/sweater patterns from scratch!** Instead: (a) audit & mathematically verify every row/round's stitch count explicitly, (b) build exact geometric shapes with verified increase/decrease math, and (c) point makers to tested designer patterns when intricate shaping is requested.

## 1. Essential Fiber-Arts Verification Checks

1. **Always Confirm US vs. UK Crochet Terms FIRST!** A **US `dc` (double crochet)** equals a **UK `tr` (treble crochet)**! Mixing them changes project height by nearly 2x. Look for `sc` (only exists in US terms!) as the instant tell.
2. **Wash & Block Your `>= 5" x 5"` Gauge Swatch:** Measure the inner `4" x 4"` (never edge stitches) *after* washing/blocking—superwash wool grows dramatically when wet! Use the suite's companion `craft_materials_and_gauge_calc.py` tool (in `craft-woodworking-joinery-and-finishing`) to recalculate stitch counts accurately if your gauge differs.
3. **Verify Every Increase/Decrease Round Explicitly**:
   - Standard flat crochet circle: start `6 sc` in magic ring -> add `+6 sc` evenly per round (`6, 12, 18, 24, 30...`). If a pattern ruffles/waves = too many increases; if it cups into a bowl = too few increases!
   - Always check `Previous Round Stitches + Increases - Decreases == Stated End Count`.
4. **Yarn Substitution Check:** Match **grist (meters/yards per 100g)** + **fiber drape** (cotton is heavy & inelastic; wool has spring/memory), not just generic weight labels like "Worsted"!

Consult `references/gauge-conversion-and-pattern-verification.md` for US-vs-UK conversion tables and a 5-point fake-AI-pattern red-flag detector.
