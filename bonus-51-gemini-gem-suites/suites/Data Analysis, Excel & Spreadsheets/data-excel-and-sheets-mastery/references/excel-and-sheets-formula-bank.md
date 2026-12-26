# Excel & Google Sheets Modern Formula Bank

| Task | Modern Clean Formula |
| :--- | :--- |
| Safe exact lookup | `=XLOOKUP(A2, Lookup!$A:$A, Lookup!$B:$B, "Missing")` |
| Multi-condition sum | `=SUMIFS(Sales!$D:$D, Sales!$B:$B, "North", Sales!$C:$C, ">=2026-01-01")` |
| Dynamic filtered list | `=SORT(FILTER(Data!A2:D100, Data!C2:C100="Active"), 4, FALSE)` |
| Google Sheets auto-fill column | `=ARRAYFORMULA(IF(A2:A="", "", B2:B * C2:C))` |
| Readable multi-step formula | `=LET(rev, B2*C2, cost, B2*D2, IF(rev=0, 0, (rev-cost)/rev))` |
| Clean messy whitespace/case | `=TRIM(PROPER(A2))` |
