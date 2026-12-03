# Dataset setup

This project uses the Olist Brazilian E-Commerce Public Dataset.

Source: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

## Steps

1. Download the dataset from Kaggle.
2. Extract the archive.
3. Place the original CSV files in `data/raw/`.
4. Keep source files unchanged; write cleaned outputs to `data/processed/`.

The repository intentionally does not track raw or processed data files. This avoids large commits and keeps the repository focused on code, documentation, and reproducible analysis.

## Expected source tables

The dataset distribution includes CSV files covering orders, customers, order items, products, sellers, payments, reviews, geolocation, and product-category translations. Confirm the exact filenames and columns against the downloaded release before writing ingestion code.

Do not upload credentials, private customer data, or unrelated personal information.
