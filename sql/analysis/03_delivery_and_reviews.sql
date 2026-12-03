-- 03_delivery_and_reviews.sql
-- Delivery metrics use delivered orders with valid timestamps only.
-- A late order is delivered after its estimated delivery date.

WITH delivery AS (
    SELECT
        order_id,
        order_purchase_timestamp,
        order_delivered_customer_date,
        order_estimated_delivery_date,
        EXTRACT(EPOCH FROM (
            order_delivered_customer_date - order_purchase_timestamp
        )) / 86400.0 AS delivery_days,
        order_delivered_customer_date > order_estimated_delivery_date AS is_late
    FROM raw.orders
    WHERE order_status = 'delivered'
      AND order_purchase_timestamp IS NOT NULL
      AND order_delivered_customer_date IS NOT NULL
      AND order_estimated_delivery_date IS NOT NULL
      AND order_delivered_customer_date >= order_purchase_timestamp
)
SELECT
    COUNT(*) AS eligible_delivered_orders,
    AVG(delivery_days) AS average_delivery_days,
    PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY delivery_days) AS median_delivery_days,
    COUNT(*) FILTER (WHERE is_late) AS late_orders,
    ROUND(100.0 * COUNT(*) FILTER (WHERE is_late) / NULLIF(COUNT(*), 0), 2)
        AS late_delivery_rate_pct
FROM delivery;

-- Review association. Aggregate reviews to one row per order before joining.
WITH review_per_order AS (
    SELECT order_id, AVG(review_score::numeric) AS average_review_score
    FROM raw.order_reviews
    GROUP BY order_id
),
delivery AS (
    SELECT
        order_id,
        order_delivered_customer_date > order_estimated_delivery_date AS is_late
    FROM raw.orders
    WHERE order_status = 'delivered'
      AND order_delivered_customer_date IS NOT NULL
      AND order_estimated_delivery_date IS NOT NULL
)
SELECT
    d.is_late,
    COUNT(*) AS reviewed_orders,
    AVG(r.average_review_score) AS average_review_score
FROM delivery AS d
JOIN review_per_order AS r USING (order_id)
GROUP BY d.is_late
ORDER BY d.is_late;
