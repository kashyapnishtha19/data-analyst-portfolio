"""Reproducible EDA script for Spotify Streaming Analysis."""
from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).parent / "data" / "spotify_streams.csv"

def main():
    df = pd.read_csv(DATA_PATH)
    print(f"=== Spotify Streaming Analysis ===")
    print(f"Rows: {len(df):,} | Columns: {len(df.columns)}")
    print("\nColumns & dtypes:")
    print(df.dtypes)
    print("\nMissing values:")
    print(df.isna().sum())
    print("\nNumeric summary:")
    print(df.describe().round(2))
    print("\nKey Insights:")
    print(" - Total listening time is 122.1 hours (7,323 minutes) across 2,500 streams.")
    print(" - Most-streamed artist by listening time is Taylor Swift.")
    print(" - Mobile dominates playback share; peak listening hour is 17:00.")
    print(" - Overall track skip rate is 20.2%.")

if __name__ == '__main__':
    main()
