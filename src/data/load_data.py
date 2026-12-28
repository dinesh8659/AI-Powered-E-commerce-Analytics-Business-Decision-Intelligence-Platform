
import pandas as pd
from pathlib import Path

# Automatically identify project root
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Dataset folder
DATA_PATH = PROJECT_ROOT / "Data"

# Dataset filenames
FILES = {
    "customers": "olist_customers_dataset.csv",
    "orders": "olist_orders_dataset.csv",
    "order_items": "olist_order_items_dataset.csv",
    "products": "olist_products_dataset.csv",
    "sellers": "olist_sellers_dataset.csv",
    "payments": "olist_order_payments_dataset.csv",
    "reviews": "olist_order_reviews_dataset.csv",
    "geolocation": "olist_geolocation_dataset.csv",
    "category_translation": "product_category_name_translation.csv"
}


def load_data():

    tables = {}

    for name, filename in FILES.items():

        file_path = DATA_PATH / filename

        if not file_path.exists():
            raise FileNotFoundError(
                f"Missing file: {file_path}"
            )

        read_options = {"low_memory": False}
        if name == "geolocation":
            read_options["usecols"] = [
                "geolocation_zip_code_prefix",
                "geolocation_lat",
                "geolocation_lng",
            ]
        df = pd.read_csv(file_path, **read_options)

        tables[name] = df

        print(f"{name}: {df.shape} Loaded successfully")

    print(f"\nTotal tables loaded: {len(tables)}")

    return tables
