"""Export only aggregate rows to the static dashboard."""
from pathlib import Path
import json
import pandas as pd

root = Path(__file__).resolve().parent.parent
sales = pd.read_csv(root / 'Results/performance.csv').rename(columns={
    'Month':'month', 'Country':'country', 'CustomerStatus':'status',
    'Invoices':'orders', 'Units':'units', 'Amount':'amount'
})[['month','country','status','orders','units','amount']]
segments = pd.read_csv(root / 'Results/rfm_summary.csv')
assert sales.amount.sum() == 10666684544 and sales.orders.sum() == 19960
assert segments.Customers.sum() == 4338
assert abs(segments.GrossGBP.sum() - sales.loc[sales.status=='Identified','amount'].sum()/1000) < 0.05
(root/'docs/data.js').write_text(
    'const data='+sales.to_json(orient='records')+';\nconst rfm='+segments.to_json(orient='records')+';\n', encoding='utf8')
