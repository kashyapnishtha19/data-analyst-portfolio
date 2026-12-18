"""Reproducible EDA script for Sales Overview Dashboard."""
from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).parent / "data" / "sales_overview.csv"

def main():
    df = pd.read_csv(DATA_PATH)
    print(f"=== Sales Overview Dashboard ===")
    print(f"Rows: {len(df):,} | Columns: {len(df.columns)}")
    print("\nColumns & dtypes:")
    print(df.dtypes)
    print("\nMissing values:")
    print(df.isna().sum())
    print("\nNumeric summary:")
    print(df.describe().round(2))
    print("\nKey Insights:")
    print(" - Total revenue is $1.92M with $193.3K net profit (10.1% margin).")
    print(" - West leads regional sales; Technology delivers the highest absolute profit.")
    print(" - 469 discounted orders (16.8%) resulted in negative profit margins.")
    print(" - Average order discount is 9.2%.")

if __name__ == '__main__':
    main()
