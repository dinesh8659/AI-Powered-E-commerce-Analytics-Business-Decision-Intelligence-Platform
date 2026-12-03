# Jupyter notebooks

Notebooks are the project's executable analysis narrative. Run them in order after downloading the dataset.

## Planned sequence

| Notebook | Purpose |
|---|---|
| `01_dataset_inventory.ipynb` | File inventory, dimensions, columns, data types and table grain |
| `02_data_quality.ipynb` | Missing values, duplicate keys, invalid values and relationship checks |
| `03_data_cleaning.ipynb` | Reproducible cleaning and curated outputs |
| `04_sales_and_revenue_analysis.ipynb` | Orders, item sales, freight, payments and time trends with precise definitions |
| `05_customer_analysis.ipynb` | Customer activity, repeat purchase and cohort analysis where supported |
| `06_product_and_seller_analysis.ipynb` | Category and seller performance |
| `07_delivery_and_reviews.ipynb` | Delivery intervals, late deliveries and review associations |
| `08_rfm_segmentation.ipynb` | RFM features, clustering and segment interpretation |
| `09_delivery_modeling.ipynb` | Prediction feasibility, baseline, validation and error analysis |

Notebooks should be added as each stage is implemented; this list is a plan, not a claim that the notebooks already exist.

## Notebook standards

- Use relative paths from the repository root or a documented project configuration.
- Start with the business question and end with findings, limitations and next actions.
- Explain important transformations and metric definitions.
- Avoid hard-coded personal machine paths.
- Set random seeds for reproducible experiments.
- Restart the kernel and run all cells before committing.
- Move stable reusable logic into `src/`.
- Do not save raw customer records or large outputs in notebook cells.
