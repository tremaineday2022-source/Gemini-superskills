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
