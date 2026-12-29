"""Run the complete local analysis from the unchanged source CSV."""
import sqlite3
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pandas as pd
from lesson_10 import clean, verify, export, OUT, ROOT

def analyze(df):
    db = sqlite3.connect(OUT / "retail.sqlite")
    try:
        df.to_sql("transactions", db, if_exists="replace", index=False, chunksize=10000)
        for view in ("customers", "stock", "markets", "performance", "sales"):
            db.execute(f"DROP VIEW IF EXISTS {view}")
        db.executescript((ROOT / "analysis/analysis.sql").read_text())
        for view in ("performance", "markets", "stock", "customers"):
            table = pd.read_sql_query(f"SELECT * FROM {view}", db)
            table.to_csv(OUT / (view + ".csv"), index=False, encoding="utf-8-sig")
        groups = pd.read_csv(OUT / "performance.csv")
        sales = df[df["DataStatus"] == "Sale"]
        assert groups["Amount"].sum() == sales["SalesMilliGBP"].sum()
        assert groups["Invoices"].sum() == sales["InvoiceNo"].nunique()
        assert groups["Lines"].sum() == len(sales)
        print("Units, invoices, gross GBP:", db.execute(
            "SELECT sum(Units),sum(Invoices),sum(Amount)/1000.0 FROM performance").fetchone())
        print("Identified buyers:", db.execute("SELECT count(*) FROM customers").fetchone()[0])
        print("Top 3 markets:", db.execute("SELECT Country,SharePct FROM markets LIMIT 3").fetchall())
        print("Extra identical sale lines and value:",db.execute(
            "SELECT count(*),sum(SalesMilliGBP)/1000.0 FROM sales WHERE ExtraDuplicate=1").fetchone())
    finally:
        db.close()

if __name__ == "__main__":
    df = clean()
    verify(df)
    export(df)
    analyze(df)
    print("Pandas and SQL checks passed. See Results/.")
