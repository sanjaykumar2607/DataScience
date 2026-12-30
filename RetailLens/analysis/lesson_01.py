"""Lesson 1 | How many lines belong to one invoice?"""
import csv
import sys
from decimal import Decimal
from pathlib import Path

# Change only this number for your second run. Invoice IDs are text.
invoice = "536365"
if len(sys.argv) > 1:
    invoice = sys.argv[1]
file = Path(__file__).resolve().parent.parent / "Data" / "transactions.csv"

line_count = 0
unit_count = 0
invoice_total = Decimal("0")

print("Invoice:", invoice)
with file.open(encoding="utf-8-sig", newline="") as source:
    for row in csv.DictReader(source):
        if row["InvoiceNo"] != invoice:
            continue

        quantity = int(row["Quantity"])
        price = Decimal(row["UnitPrice"])
        line_total = quantity * price
        print(f'{row["StockCode"]:10} {quantity:4} x GBP {price:.2f} = GBP {line_total:.2f}')

        line_count += 1
        unit_count += quantity
        invoice_total += line_total

print("Product lines:", line_count)
print("Units:", unit_count)
print(f"Invoice total: GBP {invoice_total:.2f}")
