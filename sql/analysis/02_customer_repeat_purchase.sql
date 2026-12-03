-- 02_customer_repeat_purchase.sql
-- customer_unique_id is used as the customer identity across customer records.
-- Restricting to delivered orders is a deliberate initial scope; document changes.

WITH eligible_orders AS (
    SELECT
        c.customer_unique_id,
        o.order_id
    FROM raw.orders AS o
    JOIN raw.customers AS c USING (customer_id)
    WHERE o.order_status = 'delivered'
      AND c.customer_unique_id IS NOT NULL
),
orders_per_customer AS (
    SELECT customer_unique_id, COUNT(DISTINCT order_id) AS order_count
    FROM eligible_orders
    GROUP BY customer_unique_id
)
SELECT
    COUNT(*) AS eligible_customers,
    COUNT(*) FILTER (WHERE order_count > 1) AS repeat_customers,
    ROUND(
        100.0 * COUNT(*) FILTER (WHERE order_count > 1) / NULLIF(COUNT(*), 0),
        2
    ) AS repeat_customer_rate_pct
FROM orders_per_customer;

-- Distribution: number of customers by number of delivered orders.
WITH eligible_orders AS (
    SELECT c.customer_unique_id, o.order_id
    FROM raw.orders AS o
    JOIN raw.customers AS c USING (customer_id)
    WHERE o.order_status = 'delivered'
      AND c.customer_unique_id IS NOT NULL
),
orders_per_customer AS (
    SELECT customer_unique_id, COUNT(DISTINCT order_id) AS order_count
    FROM eligible_orders
    GROUP BY customer_unique_id
)
SELECT order_count, COUNT(*) AS customer_count
FROM orders_per_customer
GROUP BY order_count
ORDER BY order_count;
