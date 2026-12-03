-- 01_sales_and_order_performance.sql
-- Assumes CSVs have been loaded into PostgreSQL schema raw with table names:
-- raw.orders and raw.order_items. Confirm column names and data types first.
-- Item sales value is not accounting revenue or profit.

-- A. Order-status distribution: inspect before choosing exclusions.
SELECT order_status, COUNT(*) AS order_count
FROM raw.orders
GROUP BY order_status
ORDER BY order_count DESC;

-- B. Monthly item sales value, freight and distinct orders for delivered orders.
SELECT
    DATE_TRUNC('month', o.order_purchase_timestamp)::date AS purchase_month,
    SUM(oi.price) AS item_sales_value,
    SUM(oi.freight_value) AS freight_value,
    COUNT(DISTINCT o.order_id) AS distinct_orders,
    COUNT(*) AS item_rows
FROM raw.orders AS o
JOIN raw.order_items AS oi USING (order_id)
WHERE o.order_status = 'delivered'
GROUP BY 1
ORDER BY 1;

-- C. Average item sales value per delivered order (not average item price).
WITH order_values AS (
    SELECT
        o.order_id,
        SUM(oi.price) AS order_item_sales_value
    FROM raw.orders AS o
    JOIN raw.order_items AS oi USING (order_id)
    WHERE o.order_status = 'delivered'
    GROUP BY o.order_id
)
SELECT
    COUNT(*) AS delivered_orders,
    SUM(order_item_sales_value) AS total_item_sales_value,
    AVG(order_item_sales_value) AS average_item_sales_value_per_order
FROM order_values;
