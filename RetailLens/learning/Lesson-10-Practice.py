"""Run from 02-Ecommerce. Add each answer under its question."""
import pandas as pd

df = pd.read_csv("Data/transactions.csv", dtype={
    "InvoiceNo": "string", "StockCode": "string", "CustomerID": "string"
})
print(df.shape)

# 1. Print missing counts. Flag identical rows before adding other columns.

# 2. Convert InvoiceDate. Extract year-month, keeping the two Decembers separate.

# 3. Keep IDs missing. Add Guest and Identified labels in a separate column.

# 4. Strip outside spaces, collapse internal spaces and capitalize descriptions.

# 5. Assign one status per row: Cancellation, Quantity Review, Price Review or Sale.

# 6. Calculate sales only for Sale rows. Compare to Excel.

# 7. Challenge: how much gross sales would be lost by removing extra duplicate sale lines?
