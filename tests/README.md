# Automated tests

Test reusable code in `src/`; keep tests deterministic and independent of the full Olist download.

## Test priorities

- Data cleaning preserves expected columns and types.
- Key validation detects duplicate or missing identifiers.
- KPI calculations handle nulls, empty inputs and boundary dates.
- Feature engineering uses only information available at prediction time.
- Train/test splitting prevents leakage.
- Model evaluation returns expected metrics and handles class imbalance where relevant.

Run tests from the repository root:

```bash
pytest -q
```

Add fixtures with small synthetic examples. Do not include real customer-level records in test fixtures.
