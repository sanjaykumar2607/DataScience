from pathlib import Path
import pandas as pd

results = Path(__file__).resolve().parent.parent / "Results"

# Snapshot: 10 Dec 2011, one day after the last transaction.
df = pd.read_csv(results / "customers.csv", dtype={"CustomerID":"string"})
assert df.CustomerID.is_unique and df.CustomerID.notna().all()
for score, col in [("R","RecencyDays"), ("F","Frequency"), ("M","MonetaryGBP")]:
    # Equal values receive the same average rank. Fewer days is better.
    pct = df[col].rank(pct=True, ascending=(score != "R"))
    df[score] = pd.cut(pct, [0,.2,.4,.6,.8,1], labels=[1,2,3,4,5]).astype(int)
df["RFM"] = df.R*100 + df.F*10 + df.M

def segment(row):
    r, f, m = row.R, row.F, row.M
    if r >= 4 and f >= 4 and m >= 4:
        return "Champions"
    if r <= 2 and (f >= 4 or m >= 4):
        return "At risk"
    if r >= 3 and f >= 4:
        return "Frequent buyers"
    if r >= 4 and row.Frequency == 1:
        return "Recent one-time"
    if r <= 2:
        return "Inactive"
    return "Other active"

df["Segment"] = df.apply(segment, axis=1)
summary = df.groupby("Segment").agg(Customers=("CustomerID","size"),
    GrossGBP=("MonetaryGBP","sum"), AvgDays=("RecencyDays","mean"))
assert summary.Customers.sum() == 4338
print(summary.round(2))
df.to_csv(results / "rfm_customers.csv", index=False)
summary.round(2).to_csv(results / "rfm_summary.csv")
