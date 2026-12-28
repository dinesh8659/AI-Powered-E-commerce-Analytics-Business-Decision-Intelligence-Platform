
import pandas as pd


def generate_quality_report(tables):

    reports = []

    for name, df in tables.items():

        reports.append({
            "table": name,
            "rows": len(df),
            "columns": len(df.columns),
            "missing_cells": df.isnull().sum().sum(),
            "duplicate_rows": df.duplicated().sum(),
            "memory_mb": round(
                df.memory_usage(deep=True).sum()
                / (1024 ** 2), 2
            )
        })

    return pd.DataFrame(reports)
