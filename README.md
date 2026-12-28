# RetailLens | E-commerce sales and customer analysis

[Explore sales](https://sanjaykumar2607.github.io/RetailLens/) · [Customer segments](https://sanjaykumar2607.github.io/RetailLens/#customers) · [Analysis method](https://sanjaykumar2607.github.io/RetailLens/#method)

**Which customers and markets account for the most sales?** The UK accounted for 84.61% of gross sales. Among buyers with a customer ID, 911 Champions generated 63.8% of sales. The 405 at-risk buyers are a possible audience for a controlled retention experiment.

![RetailLens interactive dashboard](Preview.png)

## Reproduce the analysis

Use Python 3.12 from the project root. The source CSV is included.

```sh
python -m pip install -r requirements.txt
python run_analysis.py
python rfm.py
python build_site.py
```

Open docs/index.html locally. The browser uses aggregated data only. GitHub Pages serves docs/. The [Power BI project](PowerBI/Retail.pbip) has its own embedded snapshot. Open it in Power BI Desktop and choose Refresh. See the [report preview](Retail-Overview.png) and [analysis guide](GUIDE.md).

| Stage | Implementation |
|---|---|
| Validation and cleaning | [Pandas](lesson_10.py) checks missing IDs, duplicate lines and cancellation priorities. |
| Market and buyer analysis | [SQLite](analysis.sql) groups invoice lines and ranks markets. |
| Segmentation | [RFM](rfm.py) uses 10 December 2011 as the reference date. Tied values receive their average percentile rank. |
| Trends | [Monthly analysis](monthly.py) excludes incomplete December 2011 from month-on-month comparisons. |
| Reporting | [Interactive dashboard](docs/index.html) exports filtered monthly data. The Power BI model uses six DAX measures. |

## Scope and checks

541,909 lines yield 530,104 positive sales lines and 19,960 distinct sales invoices. Gross sales before returns total £10,666,684.54. The same metric for Germany is £228,867.14. Unidentified transactions count toward gross sales but do not enter RFM scoring. Identical lines remain included because the dataset lacks a unique line ID. Service charges can appear among stock codes. Costs are unavailable.

## Data credit

Daqing Chen (2015), [Online Retail](https://doi.org/10.24432/C5BW33), UCI Machine Learning Repository, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Original Excel workbook and CSV derivative with standardized dates and prices. [Invoice exercise and field notes](START-HERE.md).

Independent portfolio project by Sanjay Kumar Tummala.
