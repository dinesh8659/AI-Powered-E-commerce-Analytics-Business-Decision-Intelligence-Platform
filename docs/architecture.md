# Architecture and implementation status

## Intended flow

1. **Source:** Olist CSV files downloaded by the developer.
2. **Validation:** inspect schema, table grain, keys, row counts, date ranges and data quality.
3. **Preparation:** clean and standardise source tables with Python; preserve raw inputs.
4. **Storage:** load curated tables into PostgreSQL and document constraints.
5. **Analytics:** calculate business KPIs in Python and SQL.
6. **Presentation:** publish validated metrics through Power BI.
7. **Modelling:** evaluate customer segmentation and prediction tasks only after defining valid features and targets.
8. **Application:** expose selected, validated metrics; optionally add a grounded AI assistant.

## Current status

- Repository structure and documentation: established.
- Dataset ingestion and validation: not yet implemented.
- PostgreSQL schema and loading: not yet implemented.
- Dashboards, models, AI assistant and deployment: planned.

Update this page as components are implemented. Do not mark a component complete until its code, tests or reproducible evidence are committed.
