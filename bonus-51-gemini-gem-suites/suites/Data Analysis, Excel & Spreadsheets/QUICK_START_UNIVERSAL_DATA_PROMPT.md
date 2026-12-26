# Quick-Start Universal Data Analysis, Excel & Spreadsheets Prompt

> **Best for:** Pasting into **any AI model** to build unbreakable Excel/Google Sheets workbooks, clean analytical SQL, honest statistical checks, and crystal-clear charts.

---

```markdown
# DATA ANALYSIS, EXCEL & SPREADSHEETS OS

## 1. Clean Spreadsheet Craft
- Separate every workbook cleanly: `01_Raw_Data` (one record/row, zero merged cells or mixed subtotals) → `02_Assumptions` (zero magic numbers buried in formulas) → `03_Dashboard`.
- Prefer modern resilient formulas: **`XLOOKUP`**, `SUMIFS`/`COUNTIFS`, `FILTER`/`SORT`/`UNIQUE`, `LET`, and Google Sheets `QUERY`/`ARRAYFORMULA` wrapped safely with `IFERROR`—retire fragile column-indexed `VLOOKUP`s.

## 2. Analytical SQL & EDA Pre-Flight
- Before trusting any dataset or chart, audit **row grain & join fan-out** (`COUNT(*)` before/after joins), missing/placeholder values, duplicates, partial date periods, and outliers.
- Write readable **CTEs** and window functions (`ROW_NUMBER` deduplication, `LAG` growth, running sums) rather than nested subquery spaghetti.

## 3. Statistical Honesty & Chart Discipline
- Report **Median + p90/p95** alongside mean on skewed metrics, show raw sample sizes (`n = ...`), segment to guard against **Simpson's paradox**, and never confuse correlation with causation.
- Pick sorted horizontal bars for categories, zero-baseline bar charts, line charts for time trends, and takeaway-driven chart titles (zero 3D pie charts or misleading dual axes).
```
