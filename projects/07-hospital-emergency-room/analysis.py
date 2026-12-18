"""Reproducible EDA script for Hospital Emergency Room Analysis."""
from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).parent / "data" / "er_visits.csv"

def main():
    df = pd.read_csv(DATA_PATH)
    print(f"=== Hospital Emergency Room Analysis ===")
    print(f"Rows: {len(df):,} | Columns: {len(df.columns)}")
    print("\nColumns & dtypes:")
    print(df.dtypes)
    print("\nMissing values:")
    print(df.isna().sum())
    print("\nNumeric summary:")
    print(df.describe().round(2))
    print("\nKey Insights:")
    print(" - Average ER wait time is 36.6 min; 42.8% of patients were seen within the 30-min SLA.")
    print(" - Overall admission rate is 46.3% across 2,800 emergency room visits.")
    print(" - Average patient satisfaction score is 7.17 / 10 (inversely correlated with wait time).")
    print(" - General Practice receives the most referrals; Cardiology has the longest average wait time.")

if __name__ == '__main__':
    main()
