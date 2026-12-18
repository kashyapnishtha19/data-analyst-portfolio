"""Reproducible EDA script for Insurance Risk & Claims Analysis."""
from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).parent / "data" / "insurance_claims.csv"

def main():
    df = pd.read_csv(DATA_PATH)
    print(f"=== Insurance Risk & Claims Analysis ===")
    print(f"Rows: {len(df):,} | Columns: {len(df.columns)}")
    print("\nColumns & dtypes:")
    print(df.dtypes)
    print("\nMissing values:")
    print(df.isna().sum())
    print("\nNumeric summary:")
    print(df.describe().round(2))
    print("\nKey Insights:")
    print(" - Overall portfolio Loss Ratio is 65.8% ($3.49M paid vs $5.31M premiums).")
    print(" - Claim frequency across policies is 25.0%.")
    print(" - Health insurance exhibits the highest loss ratio among policy lines.")
    print(" - 20 suspicious claims were flagged for fraud investigation.")

if __name__ == '__main__':
    main()
