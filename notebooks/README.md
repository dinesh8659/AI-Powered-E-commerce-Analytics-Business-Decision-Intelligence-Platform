# Notebooks

Use numbered notebooks to make the workflow easy to follow and execute in order.

Suggested sequence:

1. `01_dataset_overview.ipynb` — inspect files, columns, dimensions, and relationships.
2. `02_data_quality_assessment.ipynb` — assess missing values, duplicates, types, and validity.
3. `03_data_cleaning.ipynb` — create cleaned analytical tables.
4. `04_exploratory_data_analysis.ipynb` — investigate business KPIs and trends.
5. `05_customer_rfm_segmentation.ipynb` — build and evaluate customer segments.
6. `06_delivery_analysis_model.ipynb` — analyse delivery performance and test predictive models.

Keep reusable functions in `src/` rather than duplicating large code blocks across notebooks. Restart the kernel and run notebooks from top to bottom before committing.
