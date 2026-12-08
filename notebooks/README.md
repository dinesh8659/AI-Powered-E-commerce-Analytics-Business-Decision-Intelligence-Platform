# Jupyter notebooks

Keep notebooks focused on one business question. Run them in order and publish only results that have been reproduced from the dataset.

## Planned sequence

| Notebook | Purpose |
|---|---|
| `01_data_understanding.ipynb` | Inspect all source files, missing values, duplicates, date ranges and key relationships |
| `02_data_cleaning.ipynb` | Clean data using documented business rules; preserve raw files |
| `03_business_analysis.ipynb` | Analyse orders, item sales value, products, sellers, deliveries and reviews |
| `04_customer_analysis.ipynb` | Analyse repeat purchases and calculate customer RFM features |
| `05_customer_segmentation.ipynb` | Evaluate customer groups and interpret their actual behaviour |
| `06_ai_recommendations.ipynb` | Prepare structured evidence and test the recommendation prompts/rules |

The Phase 3 notebook creates `reports/data_quality_report.md` when executed. The sequence above is a plan; notebooks should be added as each stage is completed.

## Standards

- Begin with a clear business question.
- Explain important code, assumptions and metric definitions.
- End with actual findings, limitations and possible next actions.
- Use relative paths; avoid machine-specific paths.
- Keep raw source files unchanged.
- Set random seeds for reproducible experiments.
- Move reusable functions into `src/`.
- Restart and run all cells before committing.
