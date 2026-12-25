-- Azure SQL example. Bind these parameters from orchestration.
-- Capture @upper_bound once from the source before copying.
DECLARE @last_watermark datetime2(7) = '2026-12-01T00:00:00';
DECLARE @upper_bound datetime2(7) = SYSUTCDATETIME();
-- Assumes dbo.Orders(order_id, customer_id, amount, updated_at) exists.
SELECT order_id, customer_id, amount, updated_at
FROM dbo.Orders
WHERE updated_at >= @last_watermark AND updated_at <= @upper_bound
ORDER BY updated_at, order_id;
-- Persist upper bound only after target merge and reconciliation succeed.
-- Use CDC or overlap for late changes older than the watermark.
