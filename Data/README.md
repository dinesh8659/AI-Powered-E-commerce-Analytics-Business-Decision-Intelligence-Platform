# Data setup and governance

## Source

[Brazilian E-Commerce Public Dataset by Olist (Kaggle)](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)

Download the dataset from its original source and review the current licence and terms before use. The project does not redistribute the source data.

## Expected source tables

The commonly distributed dataset contains CSV files for:

- customers
- orders
- order items
- products
- sellers
- payments
- order reviews
- geolocation
- product category name translation

Verify the exact filenames, column names, encoding, row counts and date ranges in the downloaded release. Do not assume the source has not changed.

## Local setup

1. Download and extract the Kaggle archive.
2. Place the original CSV files in `data/raw/`.
3. Do not edit the raw files.
4. Write cleaned outputs to `data/processed/`.
5. Record any excluded rows, type conversions, deduplication rules and assumptions in the relevant notebook or documentation.

Both data directories are git-ignored. Keep the `.gitkeep` files so the folder structure remains visible in Git.

## Data handling rules

- Do not commit raw or processed customer-level records.
- Do not publish personal information or attempt to re-identify individuals.
- Use aggregated outputs for screenshots and demonstrations.
- Check the dataset licence and terms before publishing derived files.
- Keep data dictionaries and code in Git; keep bulky data files outside Git.
