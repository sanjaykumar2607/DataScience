"""Run after run_analysis.py. Amount in performance.csv is in thousandths of GBP."""
from pathlib import Path
import pandas as pd

root = Path(__file__).resolve().parent.parent
df = pd.read_csv(root / "Results/performance.csv")
monthly = df.groupby("Month")[["Amount", "Units", "Invoices"]].sum().sort_index()
assert list(monthly.index) == list(pd.period_range("2010-12", "2011-12", freq="M").astype(str))
monthly["SalesGBP"] = monthly.pop("Amount") / 1000
sales = monthly["SalesGBP"]
monthly["PreviousGBP"] = sales.shift(1)
monthly["Coverage"] = "Full"
monthly.loc["2011-12", "Coverage"] = "Partial: 1-9 Dec"
full = monthly["Coverage"].eq("Full")
monthly["MoM_Pct"] = sales.pct_change(fill_method=None).mul(100).where(full & full.shift(1, fill_value=False))
monthly["CumulativeGBP"] = sales.cumsum()
monthly["AvgInvoiceGBP"] = sales / monthly["Invoices"]
assert round(sales.sum(), 2) == 10666684.54
assert monthly["Invoices"].sum() == 19960
print(monthly[["SalesGBP", "MoM_Pct", "CumulativeGBP"]].round(2))
print("Highest growth:", monthly["MoM_Pct"].idxmax())
monthly.to_csv(root / "Results/monthly_sales.csv", float_format="%.2f")
