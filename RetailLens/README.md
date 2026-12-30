# RetailLens | E-commerce sales and customer analysis

[Live dashboard](https://sanjaykumar2607.github.io/DataScience/RetailLens/) · [Download ZIP](https://github.com/sanjaykumar2607/DataScience/archive/refs/heads/main.zip) · [Power BI project](PowerBI/Retail.pbip) · [Source files](analysis/)

The UK accounted for **84.61%** of gross sales. Among customers with an ID, 911 Champions generated 63.8% of sales. The 405 at-risk buyers are a possible audience for a controlled retention experiment.

Try the **Germany** filter and compare gross sales with the SQL result of **£228,867.14**. Reset the filters to return to **£10,666,684.54** across 19,960 sales invoices.

![RetailLens dashboard overview](docs/preview.png)

## Open the dashboard

1. [Download the complete project](https://github.com/sanjaykumar2607/DataScience/archive/refs/heads/main.zip) and extract the ZIP.
2. Open `DataScience-main/RetailLens/docs/index.html` in a browser.
3. To edit the project, open the extracted folder in VS Code. Keep the folder structure intact.

The included browser dashboard runs without Python or Power BI.

## Rebuild the analysis

Use Python 3.12. Run these commands from the extracted folder. Only the package installation needs internet access.

```sh
python -m pip install -r requirements.txt
python run.py
```

Close any open result spreadsheets first. The runner checks invoice 536365, cleans the CSV, runs SQLite queries, calculates monthly growth and RFM segments, then rebuilds `docs/data.js`. Reload `docs/index.html` to view the result.

### Outputs

- `Results/retail.sqlite` contains the transactions and analytical views.
- `Results/quality.csv`, `markets.csv` and `monthly_sales.csv` cover data quality, market share and growth.
- `Results/rfm_summary.csv` summarizes 4,338 identified buyers. The reference date is 10 December 2011. Ties receive average percentile ranks.
- Check the reference invoice without installing pandas using `python analysis/verify.py` (7 lines, 40 units, £139.12).

On Windows, you can also use `Run-Analysis.cmd` after setup. Generated files in `Results/` are excluded from Git.

## Edit the Power BI report

Open `PowerBI/Retail.pbip` in Power BI Desktop on Windows. Keep the adjacent `.Report` and `.SemanticModel` folders together. Choose **Home → Refresh** to load the embedded snapshot. Rebuilding the Python results does not replace that snapshot.

## Project files

| Location | Purpose |
| --- | --- |
| [Data](Data/) | Original Excel workbook and normalized transaction CSV |
| [Cleaning](analysis/lesson_10.py) · [SQL](analysis/analysis.sql) | Inspect validation rules, market rankings and sales views |
| [Monthly trends](analysis/monthly.py) · [RFM](analysis/rfm.py) | Edit growth and customer scoring rules |
| [Site export](analysis/build_site.py) · [Dashboard](docs/) | Regenerate aggregate data and edit browser interactions |
| [Power BI](PowerBI/) · [Report preview](docs/report.png) | Inspect the report and six DAX measures |
| [Invoice exercise](learning/START-HERE.md) · [Analysis guide](learning/GUIDE.md) | Follow the Excel and Python exercises |

## Scope and checks

The last month ends on 9 December 2011, so the growth calculation excludes it from month-to-month comparisons.

541,909 lines yield 530,104 positive sales lines and 19,960 distinct sales invoices. Gross sales before returns total £10,666,684.54. The same metric for Germany is £228,867.14. Unidentified transactions count toward gross sales but do not enter RFM scoring. Identical lines remain included because the dataset lacks a unique line ID. Service charges can appear among stock codes. Costs are unavailable.

## Data credit

Daqing Chen (2015), [Online Retail](https://doi.org/10.24432/C5BW33), UCI Machine Learning Repository, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Original Excel workbook and CSV derivative with standardized dates and prices. [Invoice exercise and field notes](learning/START-HERE.md).

Independent portfolio project by Sanjay Kumar Tummala.
