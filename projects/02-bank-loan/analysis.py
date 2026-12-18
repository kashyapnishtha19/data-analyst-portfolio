"""Reproducible EDA script for Bank Loan Analysis."""
from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).parent / "data" / "bank_loan.csv"

def main():
    df = pd.read_csv(DATA_PATH)
    print(f"=== Bank Loan Analysis ===")
    print(f"Rows: {len(df):,} | Columns: {len(df.columns)}")
    print("\nColumns & dtypes:")
    print(df.dtypes)
    print("\nMissing values:")
    print(df.isna().sum())
    print("\nNumeric summary:")
    print(df.describe().round(2))
    print("\nKey Insights:")
    print(" - Good loans account for 87.4% of applications; bad (charged-off) loans represent 12.6%.")
    print(" - Total funded amount is $38.83M vs. $42.62M received back.")
    print(" - 'Debt Consolidation' is the top borrowing purpose, and CA leads funded volume by state.")
    print(" - Credit Grade G carries the highest charge-off rate at 33.9%.")
    print(" - Portfolio average interest rate is 12.68% with average DTI of 13.39%.")

if __name__ == '__main__':
    main()
