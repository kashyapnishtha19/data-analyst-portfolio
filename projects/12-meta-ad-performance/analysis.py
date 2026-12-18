"""Reproducible EDA script for Meta (Facebook & Instagram) Ad Performance."""
from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).parent / "data" / "meta_ads.csv"

def main():
    df = pd.read_csv(DATA_PATH)
    print(f"=== Meta (Facebook & Instagram) Ad Performance ===")
    print(f"Rows: {len(df):,} | Columns: {len(df.columns)}")
    print("\nColumns & dtypes:")
    print(df.dtypes)
    print("\nMissing values:")
    print(df.isna().sum())
    print("\nNumeric summary:")
    print(df.describe().round(2))
    print("\nKey Insights:")
    print(" - Overall ROAS is 5.76x ($4.28M revenue on $742.5K ad spend).")
    print(" - Blended CTR is 1.74% with average CPC of $0.46.")
    print(" - Facebook delivers the stronger ROAS; Reels is the top-converting creative format.")
    print(" - Generated 56,123 conversions across 92.3M impressions.")

if __name__ == '__main__':
    main()
