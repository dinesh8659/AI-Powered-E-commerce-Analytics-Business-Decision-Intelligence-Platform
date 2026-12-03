# Data dictionary

Populate this document after profiling the downloaded source files. Do not assume column names or types without inspecting the actual CSV release.

For each source table, document:

| Field | Description |
|---|---|
| File/table | Exact source filename and logical table name |
| Grain | What one row represents |
| Row count | Observed count after loading |
| Primary key | Candidate unique identifier and validation result |
| Foreign keys | Relationships to other tables and validation result |
| Columns | Name, observed type, meaning and null percentage |
| Date coverage | Minimum and maximum relevant timestamps |
| Quality notes | Duplicates, missing values, invalid values and decisions |

Expected subject areas include customers, orders, order items, products, sellers, payments, reviews, geolocation and category translations. Verify exact filenames and schemas against the downloaded dataset.
