
import pandas as pd


def clean_data(tables, copy_tables=True):
    """Clean Olist datasets; optionally clean freshly loaded frames in place."""

    # Keep the safe copy-by-default behaviour for other callers. The Streamlit
    # app passes freshly loaded tables and can avoid doubling peak memory.
    cleaned = (
        {name: df.copy(deep=True) for name, df in tables.items()}
        if copy_tables else tables
    )

    # 1. Convert order date columns
    order_date_columns = [
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ]

    for column in order_date_columns:
        cleaned["orders"][column] = pd.to_datetime(
            cleaned["orders"][column],
            errors="coerce"
        )

    # 2. Convert order item shipping date
    cleaned["order_items"]["shipping_limit_date"] = pd.to_datetime(
        cleaned["order_items"]["shipping_limit_date"],
        errors="coerce"
    )

    # 3. Convert review date columns
    review_date_columns = [
        "review_creation_date",
        "review_answer_timestamp"
    ]

    for column in review_date_columns:
        cleaned["reviews"][column] = pd.to_datetime(
            cleaned["reviews"][column],
            errors="coerce"
        )

    # 4. Handle missing product categories
    cleaned["products"]["product_category_name"] = (
        cleaned["products"]["product_category_name"]
        .fillna("Unknown")
    )

    # 5. Flag delivered orders with missing dates
    date_columns = [
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date"
    ]

    cleaned["orders"]["has_missing_delivery_dates"] = (
        cleaned["orders"]["order_status"].eq("delivered")
        & cleaned["orders"][date_columns].isnull().any(axis=1)
    )

    # 6. Deduplicate reviews by review_id
    print(
        "Reviews before deduplication:",
        len(cleaned["reviews"])
    )

    cleaned["reviews"] = (
        cleaned["reviews"]
        .drop_duplicates(subset=["review_id"], keep="first")
        .copy()
    )

    print(
        "Reviews after deduplication:",
        len(cleaned["reviews"])
    )

    # 7. Flag invalid payment installment values
    cleaned["payments"]["has_invalid_installments"] = (
        cleaned["payments"]["payment_installments"] < 1
    )

    return cleaned
