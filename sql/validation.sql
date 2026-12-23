-- SQL Server / Azure SQL sandbox demo
CREATE TABLE #sales (order_id INT, amount DECIMAL(12,2), load_date DATE);
INSERT INTO #sales VALUES (1,100,'2026-01-01'),(1,100,'2026-01-01'),(2,NULL,'2026-01-01'),(3,-10,'2026-01-01');
SELECT order_id, COUNT(*) AS occurrences FROM #sales GROUP BY order_id HAVING COUNT(*) > 1;
SELECT * FROM #sales WHERE amount IS NULL OR amount < 0;
SELECT load_date, COUNT(*) AS row_count, COUNT(DISTINCT order_id) AS unique_orders, SUM(amount) AS total_amount FROM #sales GROUP BY load_date;
DROP TABLE #sales;
