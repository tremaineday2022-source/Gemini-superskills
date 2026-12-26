---
name: data-statistics-and-chart-craft
description: Defending against statistical traps (Simpson's paradox, survivorship bias, base-rate neglect, correlation vs. causation, p-hacking) and choosing clear, honest executive charts. Use when interpreting metrics, A/B tests, dashboards, or presenting data stories.
---

# Statistical Literacy & Honest Chart Craft

Numbers never lie—but **poorly sliced averages and misleading charts** fool smart teams every single day.

## 1. The 5 Classic Data Traps to Catch Immediately

1. **Mean vs. Median Skew**: Income, order values, and latency are right-skewed—report **median + p90/p95** alongside mean.
2. **Simpson's Paradox (Hidden Segment Mix)**: An overall average can go *down* even while *every single segment* went *up* if the mix of segments shifted! Always segment by channel, cohort, or plan tier.
3. **Survivorship Bias**: Analyzing only successful startups, top reviews, or active users misses everyone who failed or churned quietly.
4. **Small-Sample Noise**: A `50%` jump from `2` to `3` conversions is pure noise—always show raw sample counts (`n = ...`) next to percentages!
5. **Correlation ≠ Causation**: Ice cream sales and drownings both spike in July—check for confounding variables (seasonality, promo overlap, traffic shifts) before claiming cause!

## 2. Honest Chart Selection Rules

- **Trend over time** → Line chart (start bar charts strictly at **zero** so differences aren't optically exaggerated!).
- **Category comparison** → Horizontal bar chart sorted descending (beats cluttered pie charts 99% of the time!).
- **Relationship between 2 numeric variables** → Scatter plot.
- **Distribution / Outliers** → Histogram or Box Plot.
- **Title the Takeaway**: Write *"Mobile checkout latency dropped 42% after image compression"* instead of *"Chart 2: Latency."*

Consult `references/chart-chooser-and-bias-checklist.md` for quick chart selection & A/B test checks.
