# CityPulse | NYC transportation service requests

[Live dashboard](https://sanjaykumar2607.github.io/DataScience/CityPulse/dashboard/) · [Download ZIP](https://github.com/sanjaykumar2607/DataScience/archive/refs/heads/main.zip) · [Power BI project](PowerBI/CityPulseStudio.pbip) · [Source files](analysis/)

In October 2025, NYC DOT recorded **17,436 service requests**. **63.1%** had a recorded closure within seven days. Street lighting accounted for 21.0% of requests but 46.2% of those outside that window.

Try **Brooklyn** and **Street Light Condition** in the dashboard. Of 949 requests, 73 closed within seven days. The remaining 876 are a starting point for reviewing dispatch records and closing timestamps.

![CityPulse dashboard overview](docs/1.png)

## Open the dashboard

1. [Download the complete project](https://github.com/sanjaykumar2607/DataScience/archive/refs/heads/main.zip) and extract the ZIP.
2. Open `DataScience-main/CityPulse/docs/index.html` in a browser. Select **Explore dashboard** to open the interactive report.
3. To edit the project, open the extracted folder in VS Code. Keep the folder structure intact.

The included browser dashboard runs without Python or Power BI.

## Rebuild the analysis

Python 3.12 with SQLite 3.38 or later is sufficient. The included CSV works offline. No packages or API keys are needed.

```sh
python run.py
```

Open `Results/index.html` from the extracted folder after the checks pass. The published dashboard under `docs/` stays unchanged.

### Outputs

- `Results/citypulse.sqlite` contains the cleaned tickets and reporting views.
- `Results/daily.csv` and `Results/performance.csv` contain grouped measures.
- The verification script checks 1,602 groups, 11,001 closures within seven days and the Brooklyn example above.

For a different completed month, run `python analysis/pipeline.py --month 2025-11` **in a separate copy**. This downloads data and replaces the input CSV and generated results. The API extract must be below 50,000 rows. The reference checks are specific to October 2025.

On Windows, you can also use `Run-Analysis.cmd` after setup. Generated files in `Results/` are excluded from Git.

## Edit the Power BI report

Open `PowerBI/CityPulseStudio.pbip` in Power BI Desktop on Windows. Keep the adjacent `.Report` and `.SemanticModel` folders together. Choose **Home → Refresh** to load the embedded snapshot. Rebuilding the Python results does not replace that snapshot.

## Project files

| Location | Purpose |
| --- | --- |
| [Input data](Data/) | October 2025 NYC DOT request snapshot |
| [Python pipeline](analysis/pipeline.py) | Validate dates, agency and IDs, then generate the local report |
| [SQL analysis](analysis/analysis.sql) · [Daily groups](analysis/Daily.sql) | Inspect elapsed times, aggregation and rankings |
| [Dashboard template](analysis/view.html) · [Published site](docs/) | Edit generated and published views separately |
| [Power BI](PowerBI/) · [DAX measures](PowerBI/Measures.dax) | Edit the four report pages and model |

## What the numbers mean

Of 17,436 requests, 11,001 closed within seven days (63.1%). The other 6,435 include 5,875 later closures, 524 missing closing timestamps and 36 timestamps before opening. Restricting the denominator to valid intervals changes the rate to 65.2%. Missing timestamps may indicate open tickets.

Seven days is an analytical benchmark. Administrative closure does not confirm a completed repair. The analysis uses local timestamps. Differences in case mix and small samples limit comparisons across boroughs.

| Report page | Question | Finding |
|---|---|---|
| [Borough comparison](docs/2.png) | Where is demand highest? | Queens recorded 5,318 requests. |
| [Resolution time](docs/3.png) | How quickly did cases close? | 6,233 closed within 24 hours. |
| [Data quality](docs/4.png) | Where should records be reviewed? | Queens had 340 missing and 11 reversed timestamps. |

## Source

[NYC Open Data 311](https://data.cityofnewyork.us/d/erm2-nwe9), DOT requests created October 1–31, 2025. Fields include request ID, opening and closing times, agency, issue, status and borough. No street addresses are included.

Independent portfolio project by Sanjay Kumar Tummala with AI assistance. No affiliation with NYC DOT.
