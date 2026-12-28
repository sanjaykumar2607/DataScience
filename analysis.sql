-- All amounts are stored in thousandths of GBP. Keep identical lines for Excel parity.
CREATE VIEW sales AS SELECT * FROM transactions WHERE DataStatus = 'Sale';
CREATE VIEW performance AS
SELECT Month, Country, CustomerStatus, COUNT(*) AS Lines,
       SUM(Quantity) AS Units, COUNT(DISTINCT InvoiceNo) AS Invoices,
       SUM(SalesMilliGBP) AS Amount
FROM sales GROUP BY Month, Country, CustomerStatus;

CREATE VIEW markets AS
WITH country AS (
 SELECT Country, SUM(SalesMilliGBP) AS amount, COUNT(DISTINCT InvoiceNo) AS invoices
 FROM sales GROUP BY Country
)
SELECT Country, amount / 1000.0 AS GrossGBP, invoices,
 ROUND(amount / 1000.0 / invoices, 2) AS AverageInvoiceGBP,
 ROUND(100.0*amount/SUM(amount) OVER(),2) AS SharePct,
 DENSE_RANK() OVER(ORDER BY amount DESC) AS SalesRank
FROM country ORDER BY SalesRank;

-- Source includes services and adjustments. This ranking is for stock codes.
CREATE VIEW stock AS
SELECT StockCode, MAX(CleanDescription) AS ExampleLabel,
 SUM(Quantity) AS Units, SUM(SalesMilliGBP)/1000.0 AS GrossGBP
FROM sales GROUP BY StockCode ORDER BY GrossGBP DESC;

-- Recency as of the day after the last transaction. Exclude unidentified buyers.
CREATE VIEW customers AS
SELECT CustomerID, CAST(julianday('2011-12-10')-julianday(date(MAX(Timestamp))) AS INTEGER) AS RecencyDays,
 COUNT(DISTINCT InvoiceNo) AS Frequency, SUM(SalesMilliGBP)/1000.0 AS MonetaryGBP
FROM sales WHERE CustomerID IS NOT NULL GROUP BY CustomerID;
