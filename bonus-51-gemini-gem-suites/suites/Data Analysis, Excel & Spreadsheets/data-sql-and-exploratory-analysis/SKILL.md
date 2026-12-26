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
