# SQL and PostgreSQL

SQL scripts will provide a transparent, reproducible analytical layer over curated Olist data.

## Structure

- `schema/`: table definitions, primary/foreign keys, indexes and constraints.
- `transformations/`: staging and analytical transformations or views.
- `analysis/`: business-question queries grouped by subject.

## Expected business analysis

1. Monthly order and item-sales trends.
2. Average order value with a documented definition.
3. Category and seller contribution.
4. Customer repeat-purchase behaviour.
5. Delivery performance and review-score associations.

## Query standards

- State the grain of each table and expected join cardinality.
- Use explicit column names; avoid `SELECT *` in final analysis.
- Handle nulls and duplicate keys deliberately.
- Comment non-obvious business logic.
- Define date fields, time zones, currency units and denominators.
- Validate SQL outputs against Python calculations where practical.
