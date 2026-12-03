# Python source package

Reusable, testable project logic belongs here. Keep notebooks focused on exploration and communication.

## Planned modules

- `data/`: source loading, schema checks, validation and cleaning.
- `features/`: reusable KPI and model feature construction.
- `analytics/`: sales, customer, product, seller and delivery metrics.
- `models/`: training, validation, evaluation and inference helpers.

## Engineering expectations

- Prefer small functions with explicit inputs and outputs.
- Avoid embedding credentials or absolute local paths.
- Validate schemas and key assumptions at ingestion boundaries.
- Keep business definitions in one reusable place where practical.
- Add unit tests for transformations and metric calculations.
- Do not silently drop records; report exclusions and reasons.
