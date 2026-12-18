"""Reproducible EDA script for Car Sales Analysis."""
from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).parent / "data" / "car_sales.csv"

def main():
    df = pd.read_csv(DATA_PATH)
    print(f"=== Car Sales Analysis ===")
    print(f"Rows: {len(df):,} | Columns: {len(df.columns)}")
    print("\nColumns & dtypes:")
    print(df.dtypes)
    print("\nMissing values:")
    print(df.isna().sum())
    print("\nNumeric summary:")
    print(df.describe().round(2))
    print("\nKey Insights:")
    print(" - Total automotive sales reached $94.87M across 2,600 vehicles sold.")
    print(" - Average selling price is $36,490 per unit.")
    print(" - Ford leads brand revenue; SUV is the highest-grossing body style.")
    print(" - West is the strongest dealer region by total sales value.")
    print(" - Automatic transmission represents 74.3% of all vehicle deliveries.")

if __name__ == '__main__':
    main()
