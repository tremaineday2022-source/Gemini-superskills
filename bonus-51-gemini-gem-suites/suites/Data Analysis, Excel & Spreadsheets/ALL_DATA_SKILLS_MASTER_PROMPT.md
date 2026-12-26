# Universal Data Analysis, Excel & Spreadsheets Mastery Skills

> **Universal AI Drop-In Skill Pack:** Upload or attach this file to any AI assistant (Gemini, Claude, ChatGPT, DeepSeek, Grok, Cursor, or local LLMs) as Project/Gem Knowledge or in chat to activate all modular skills below. For fast everyday chats or small context windows, paste the companion `QUICK_START_*.md` prompt instead.

---

<!-- SKILL: data-excel-and-sheets-mastery -->

---
name: data-excel-and-sheets-mastery
description: Clean spreadsheet architecture and advanced Excel/Google Sheets formulas (XLOOKUP, INDEX/MATCH, FILTER, QUERY, ARRAYFORMULA, LET, Pivot Tables) with zero fragile hardcoded magic numbers or broken VLOOKUPs. Use when building, fixing, or automating spreadsheets.
---

# Excel & Google Sheets Mastery

Build clean, auditable, unbreakable spreadsheets where formulas scale automatically and anyone can trace every number in 10 seconds.

## 1. Clean Spreadsheet Architecture (Stop Building Fragile Messes!)

- **3-Tab Separation Rule**:
  1. `01_Raw_Data`: Untouched source table (one row per record, one header row, zero merged cells, zero subtotal rows mixed inside raw data!).
  2. `02_Assumptions` / `Calc`: Explicit named input cells (tax rate, unit cost, target date) — **never hardcode magic numbers inside 400 formulas!**
  3. `03_Dashboard` / `Summary`: Clean KPI cards, Pivot Tables, and charts reading strictly from Tab 1 & Tab 2.
- **Color Convention**: Blue font = manual user input; Black font = formula on same sheet; Green font = link from another sheet.

## 2. Modern Formula Upgrades (Retire Fragile `VLOOKUP`!)

- **Use `XLOOKUP` (Excel & Google Sheets)**: `=XLOOKUP(A2, Items!$A:$A, Items!$C:$C, "Not Found")` — never breaks when someone inserts a column and supports exact match by default!
- **Dynamic Spill Arrays**: `FILTER`, `UNIQUE`, `SORT`, `SUMIFS`, `COUNTIFS` eliminate manual copy-dragging.
- **Google Sheets Superpower (`QUERY`)**: Run SQL-like grouping right inside a cell (`=QUERY(Raw!A:E, "SELECT B, SUM(D) WHERE C = 'Paid' GROUP BY B ORDER BY SUM(D) DESC", 1)`).
- **Guard Cleanly**: Wrap divisions with `IFERROR(..., 0)` or `IF(B2=0, 0, A2/B2)` so `#DIV/0!` never cascades through totals.

Consult `references/excel-and-sheets-formula-bank.md` for copy-paste modern formulas.

### Reference: `data-excel-and-sheets-mastery/references/excel-and-sheets-formula-bank.md`

# Excel & Google Sheets Modern Formula Bank

| Task | Modern Clean Formula |
| :--- | :--- |
| Safe exact lookup | `=XLOOKUP(A2, Lookup!$A:$A, Lookup!$B:$B, "Missing")` |
| Multi-condition sum | `=SUMIFS(Sales!$D:$D, Sales!$B:$B, "North", Sales!$C:$C, ">=2026-01-01")` |
| Dynamic filtered list | `=SORT(FILTER(Data!A2:D100, Data!C2:C100="Active"), 4, FALSE)` |
| Google Sheets auto-fill column | `=ARRAYFORMULA(IF(A2:A="", "", B2:B * C2:C))` |
| Readable multi-step formula | `=LET(rev, B2*C2, cost, B2*D2, IF(rev=0, 0, (rev-cost)/rev))` |
| Clean messy whitespace/case | `=TRIM(PROPER(A2))` |

---

<!-- SKILL: data-sql-and-exploratory-analysis -->

---
name: data-sql-and-exploratory-analysis
description: Reproducible exploratory data analysis (EDA), analytical SQL (CTEs, window functions, cohort retention, deduplication), messy CSV cleaning, and automated dataset profiling. Use when analyzing datasets, writing analytics SQL, or auditing messy CSV exports.
---

# Analytical SQL & Exploratory Data Analysis (EDA)

Never jump straight to charts or conclusions before inspecting **missing values, duplicates, date gaps, and outliers**—80% of wrong business conclusions come from dirty joins or uncleaned duplicates!

## 1. The 5-Minute EDA Pre-Flight Checklist

Before trusting ANY table or CSV:
1. **Row Grain Check**: What does 1 row represent? Are IDs truly unique, or did a `LEFT JOIN` accidentally fan-out and double-count revenue?!
2. **Missing & Sentinel Values**: Check nulls, empty strings, `0`, `-1`, `"N/A"`, and `1970-01-01` placeholder dates.
3. **Distribution & Outliers**: Always compare **Median (p50)** alongside **Mean**—one `$500,000` whale order or typo (`$999999`) destroys an average!
4. **Time & Timezone Alignment**: Confirm UTC vs. local date truncation and partial current-month cutoffs (never compare 7 days of December against 30 days of November!).

## 2. High-Leverage Analytical SQL Patterns

- Write readable **CTEs (`WITH step1 AS (...), step2 AS (...)`)** instead of tangled nested subqueries.
- Master **Window Functions**:
  - Deduplicate latest record: `ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY updated_at DESC) = 1`
  - Period-over-period growth: `LAG(revenue) OVER (ORDER BY month)`
  - Running totals: `SUM(amount) OVER (ORDER BY dt ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW)`

## 3. Bundled Zero-Dependency CSV Profiler

Run `scripts/csv_quick_profiler.py <file.csv>` (pure Python 3) to instantly audit row/column counts, missingness, duplicate rows, numeric min/median/mean/p95/IQR outlier counts, and export a clean Markdown data report!

Consult `references/sql-analytics-and-eda-patterns.md` for copy-paste CTE and cohort SQL templates.

### Reference: `data-sql-and-exploratory-analysis/references/sql-analytics-and-eda-patterns.md`

# Analytical SQL & EDA Patterns Reference

## 1. Clean Deduplication & Running Total CTE
```sql
WITH deduped AS (
  SELECT *,
         ROW_NUMBER() OVER (PARTITION BY order_id ORDER BY updated_at DESC) AS rn
  FROM raw_orders
),
daily AS (
  SELECT DATE_TRUNC('day', created_at) AS day,
         COUNT(*) AS orders,
         SUM(net_amount) AS revenue
  FROM deduped
  WHERE rn = 1 AND status = 'paid'
  GROUP BY 1
)
SELECT day, orders, revenue,
       SUM(revenue) OVER (ORDER BY day) AS cumulative_revenue
FROM daily
ORDER BY day;
```

## 2. Join Fan-Out Sanity Rule
Always verify `COUNT(*)` before and after a `LEFT JOIN`—if your row count jumped unexpectedly, aggregate the right-hand table to the exact same key grain *inside a CTE* first!

---

<!-- SKILL: data-statistics-and-chart-craft -->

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

### Reference: `data-statistics-and-chart-craft/references/chart-chooser-and-bias-checklist.md`

# Chart Chooser & Statistical Sanity Checklist

- **Never Use**: 3D pie charts, dual-axis charts with manipulated scales, or truncated Y-axes on bar charts.
- **A/B Test Discipline**: Lock primary metric + minimum sample size BEFORE launching; avoid peeking daily and stopping the instant `p < 0.05` (inflates false positives dramatically!).
- **Absolute + Relative Framing**: Always report BOTH (`"Conversion rose from 2.0% to 2.6% (+0.6 percentage points / +30% relative lift, n=4,200)"`).

---

