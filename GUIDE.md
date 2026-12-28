# Online Retail | Local analysis

## Run

From the project root, double-click Run-Analysis.cmd on this PC. On a fresh Python 3.12 installation use these commands:

    python -m pip install -r requirements.txt
    python lesson_10.py
    python run_analysis.py

The first script checks and exports cleaned lines. The second rebuilds those outputs and the SQLite database. Close any open Results CSVs before running again. No original workbook is changed.

## Where to look

- Lesson-10-Practice.py contains prompts. Copy it into Practice before editing. Run from the project root.
- lesson_10.py is the reference solution. Cancellation takes precedence, followed by quantity, then price. Review flags preserve every row.
- Results/cleaned.csv contains all original columns and the audit columns. Guest marks missing IDs only.
- Results/retail.sqlite contains the transactions table and SQL views defined in analysis.sql. Amount, SalesMilliGBP and LineMilliGBP use thousandths of a pound. Divide by 1,000 for GBP.
- Results/markets.csv ranks countries by gross sales. Results/stock.csv ranks stock codes, including non-merchandise codes, with one example label per code.
- Results/customers.csv contains recency in days at 10 December 2011, distinct invoice count and gross monetary value for 4,338 identified buyers. No missing customer is treated as an individual.
- Open PowerBI/Retail.pbip in Power BI Desktop, then choose Refresh. The report contains a fixed snapshot of Results/performance.csv. Refresh reloads the snapshot and does not read subsequent edits to your CSV.

## Reconciliation

19,960 distinct sales invoices generated £10,666,684.54 across 530,104 positive lines. The 5,226 extra identical sales lines account for £24,573.74. Without a unique line ID they cannot be confirmed as errors. They remain included for comparison with Excel. These are gross positive sales lines, not net revenue or profit. December 2011 ends on the ninth.

Data credit: Daqing Chen (2015), [UCI Online Retail](https://doi.org/10.24432/C5BW33), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See START-HERE.md for CSV conversion details.
