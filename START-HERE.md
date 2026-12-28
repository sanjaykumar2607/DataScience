# Project 02 | E-commerce sales analytics

## Lesson 1 — Read one invoice

1. Open Data/OnlineRetail.xlsx in Excel. Treat this as the original. Work in a copy if you want to save formulas.
2. Compare rows 2–8. Column A repeats invoice 536365. Column B changes as the customer buys different products. Row 9 starts a different invoice.
3. In I1 type LineTotal. In I2 type =D2*F2 and fill down to I8. Quantity times unit price gives one line's value in pounds.
4. In J2 enter =SUM(D2:D8) for units. In K2 enter =SUM(I2:I8) for the invoice total.
5. Double-click Run-Lesson-01.cmd on this PC. It uses the workspace Python runtime. If you move this folder elsewhere, install Python 3 and run `python lesson_01.py`. No additional packages are required.
6. Check your answers against 7 lines, 40 units and £139.12. If you get a different total, check whether row 9 was included.
7. For your own exercise, calculate invoice 536366 in Excel. Then open lesson_01.py in a text editor, change the invoice string to "536366", save and run again. Explain why counting rows overstates the number of invoices.

## Data notes

Source: Daqing Chen, [Online Retail](https://doi.org/10.24432/C5BW33), UCI Machine Learning Repository, 2015. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

The UK retailer's transactions run from 1 December 2010 through 9 December 2011. Data/OnlineRetail.xlsx is the source workbook. Data/transactions.csv preserves the eight columns and 541,909 product lines. Dates use ISO format and numeric prices are normalized to 12 significant digits to remove floating-point display noise.

InvoiceNo identifies a document, StockCode identifies a product, Description names it, Quantity counts units, InvoiceDate records the transaction, UnitPrice is in GBP, CustomerID identifies the buyer when available and Country records the buyer's country.

There are 25,900 distinct invoice IDs, including cancellations. The next lesson will examine cancellations, missing customers and nonpositive prices before defining sales metrics. The data does not include product cost, so profit margin cannot be measured directly.
