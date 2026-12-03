# Phase 3 — Business analytics and SQL

## Objective
Turn the Olist source tables into validated business metrics and evidence-based observations.

## Workstreams
1. Sales and order performance: monthly item sales value, freight, distinct orders and average item sales value per order.
2. Product categories: category item sales value, item count and distinct orders.
3. Customer analytics: repeat purchase using `customer_unique_id`.
4. Delivery operations: delivery duration and late-delivery rate for eligible delivered orders.
5. Reviews: review-score association with late delivery, without causal claims.
6. Seller performance: delivered item sales value, item count and distinct orders.

## Files
- `notebooks/04_business_analytics.ipynb`: executable Python analysis narrative.
- `sql/analysis/01_sales_and_order_performance.sql`: order and sales metrics.
- `sql/analysis/02_customer_repeat_purchase.sql`: repeat-purchase metrics.
- `sql/analysis/03_delivery_and_reviews.sql`: delivery and review analysis.

## Execution order
1. Download the Olist CSV files and place them in `data/raw/`.
2. Complete the data-quality checks and cleaning decisions from earlier phases.
3. Run the notebook from top to bottom and inspect every output.
4. Load the source CSVs into PostgreSQL schema `raw` before running the SQL scripts.
5. Reconcile Python and SQL KPI outputs for the same population and reporting period.
6. Record actual findings, limitations and follow-up questions. Do not invent results.

## Metric and data cautions
- Item sales value is the sum of order-item `price`; it is not accounting revenue or profit.
- Freight is kept separate from item price.
- The initial sales view uses delivered orders; inspect all order statuses and justify this scope.
- One order can contain multiple order-item rows. Use distinct order IDs for order counts.
- Payment rows can be multiple per order; aggregate them to order grain before joining to item-level data.
- Use `customer_unique_id` for repeat-customer analysis rather than assuming `customer_id` is a person-level identifier.
- Reviews may have multiple records per order; aggregate before joining.
- Associations between delivery and reviews do not establish causation.
- Verify currency, date coverage, timezone assumptions, source column names and join cardinality before publishing metrics.

## Acceptance criteria
- Notebook runs end-to-end on the downloaded dataset.
- SQL scripts execute against documented PostgreSQL table names.
- KPI definitions match the implemented filters and denominators.
- Python and SQL totals reconcile within an explained tolerance.
- Findings include evidence, business interpretation, caveats and next steps.
