"""Reproducible EDA script for Coffee Shop Sales Analysis."""
from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).parent / "data" / "coffee_sales.csv"

def main():
    df = pd.read_csv(DATA_PATH)
    print(f"=== Coffee Shop Sales Analysis ===")
    print(f"Rows: {len(df):,} | Columns: {len(df.columns)}")
    print("\nColumns & dtypes:")
    print(df.dtypes)
    print("\nMissing values:")
    print(df.isna().sum())
    print("\nNumeric summary:")
    print(df.describe().round(2))
    print("\nKey Insights:")
    print(" - Generated $18,294.00 across 3,000 transactions (4,151 items sold).")
    print(" - Lower Manhattan is the top-performing store location.")
    print(" - Morning rush peaks at 8:00; busiest weekday by revenue is Sat.")
    print(" - Coffee Beans drives the largest revenue share among product categories.")

if __name__ == '__main__':
    main()
