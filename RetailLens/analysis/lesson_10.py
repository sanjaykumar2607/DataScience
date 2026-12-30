"""Lesson 10: inspect, classify and reconcile retail lines. Never overwrite raw data."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "Results"


def clean():
    # 1. IDs are labels. Preserve the original eight columns.
    df = pd.read_csv(ROOT / "Data/transactions.csv",
                     dtype={"InvoiceNo": "string", "StockCode": "string", "CustomerID": "string"})
    print("Raw shape:", df.shape)
    print("Missing values:\n", df.isna().sum())

    # 2. Compare the ORIGINAL columns before changing text, dates or missing IDs.
    df["ExtraDuplicate"] = df.duplicated(keep="first")
    print("Extra identical rows:", df["ExtraDuplicate"].sum())

    # 3. Reject unexpected dates. Keep the source date string for audit.
    df["Timestamp"] = pd.to_datetime(df["InvoiceDate"], format="%Y-%m-%d %H:%M:%S", errors="raise")
    df["Month"] = df["Timestamp"].dt.strftime("%Y-%m")
    df["CustomerStatus"] = "Identified"
    df.loc[df["CustomerID"].isna(), "CustomerStatus"] = "Guest"

    # 4. Separate cleaning from imputation. Never merge all missing IDs into one buyer.
    text = df["Description"].fillna("")
    trimmed = text.str.strip().str.replace(r"\s+", " ", regex=True)
    df["ExtraSpaces"] = trimmed.ne(text)
    df["CleanDescription"] = trimmed.str.upper().replace("", "Unknown")

    # 5. The FIRST matching rule wins, just like the Excel nested IF.
    cancelled = df["InvoiceNo"].str.startswith("C", na=False)
    df["DataStatus"] = "Sale"
    df.loc[cancelled, "DataStatus"] = "Cancellation"
    df.loc[~cancelled & (df["Quantity"] <= 0), "DataStatus"] = "Quantity Review"
    df.loc[~cancelled & (df["Quantity"] > 0) & (df["UnitPrice"] <= 0), "DataStatus"] = "Price Review"

    # 6. This dataset includes fractions of a penny. Store thousandths of GBP.
    price = df["UnitPrice"] * 1000
    assert (price - price.round()).abs().max() < 0.000001
    df["LineMilliGBP"] = price.round().astype("int64") * df["Quantity"]
    df["SalesMilliGBP"] = df["LineMilliGBP"].where(df["DataStatus"] == "Sale", 0)
    df["ValidSalesAmount"] = df["SalesMilliGBP"] / 1000
    print(df["DataStatus"].value_counts())
    print("Extra spaces:", df["ExtraSpaces"].sum())
    print(f"Gross sales: GBP {df['SalesMilliGBP'].sum()/1000:,.2f}")
    return df


def verify(df):
    assert df.shape[0] == 541909 and df["InvoiceNo"].nunique() == 25900
    assert df["ExtraDuplicate"].sum() == 5268
    assert df["Description"].isna().sum() == 1454
    assert df["CustomerID"].isna().sum() == 135080
    assert df["ExtraSpaces"].sum() == 128367
    assert df["DataStatus"].value_counts().to_dict() == {
        "Sale": 530104, "Cancellation": 9288, "Quantity Review": 1336, "Price Review": 1181}
    assert df["SalesMilliGBP"].sum() == 10666684544
    assert df.loc[df["Country"].eq("Germany"), "SalesMilliGBP"].sum() == 228867140


def export(df):
    OUT.mkdir(exist_ok=True)
    df.to_csv(OUT / "cleaned.csv", index=False, encoding="utf-8-sig")
    df.groupby("DataStatus").size().to_csv(OUT / "quality.csv", header=["Rows"])


if __name__ == "__main__":
    data = clean()
    verify(data)
    export(data)
    print("Checks passed. Open Results/cleaned.csv")
