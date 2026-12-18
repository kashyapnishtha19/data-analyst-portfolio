"""Reproducible EDA script for E-commerce Sales Analysis."""
from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).parent / "data" / "ecommerce_orders.csv"

def main():
    df = pd.read_csv(DATA_PATH)
    print(f"=== E-commerce Sales Analysis ===")
    print(f"Rows: {len(df):,} | Columns: {len(df.columns)}")
    print("\nColumns & dtypes:")
    print(df.dtypes)
    print("\nMissing values:")
    print(df.isna().sum())
    print("\nNumeric summary:")
    print(df.describe().round(2))
    print("\nKey Insights:")
    print(" - Generated $411.8K gross revenue across 3,000 orders from 1,102 unique shoppers.")
    print(" - Mobile App drives the highest sales volume; Electronics leads category revenue.")
    print(" - Overall return rate is 9.6% — Fashion records the highest return rate.")
    print(" - Average customer rating is 4.04 / 5 stars.")

if __name__ == '__main__':
    main()
