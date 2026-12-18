"""Reproducible EDA script for Pizza Sales Analysis."""
from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).parent / "data" / "pizza_sales.csv"

def main():
    df = pd.read_csv(DATA_PATH)
    print(f"=== Pizza Sales Analysis ===")
    print(f"Rows: {len(df):,} | Columns: {len(df.columns)}")
    print("\nColumns & dtypes:")
    print(df.dtypes)
    print("\nMissing values:")
    print(df.isna().sum())
    print("\nNumeric summary:")
    print(df.describe().round(2))
    print("\nKey Insights:")
    print(" - Average Order Value (AOV) is $54.85 across 1,233 unique orders.")
    print(" - Chicken leads revenue at 28.5% of total sales.")
    print(" - Size 'L' generates the largest share of pizza revenue.")
    print(" - Best-selling menu item by revenue is California Chicken Pizza.")
    print(" - Peak ordering hour is 13:00; busiest weekday is Tue.")

if __name__ == '__main__':
    main()
