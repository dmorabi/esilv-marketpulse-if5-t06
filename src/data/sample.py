"""Offline sample: synthetic prices, never real market data."""

from pathlib import Path

import pandas as pd

from src.data.quality import check_prices

SAMPLE_FILE = Path(__file__).resolve().parents[2] / "data" / "sample" / "prices.csv"


def load_sample_prices():
    """Read the three synthetic series, one column per series."""
    prices = pd.read_csv(SAMPLE_FILE, index_col="date", parse_dates=True)
    return check_prices(prices)


if __name__ == "__main__":
    sample = load_sample_prices()
    print("SYNTHETIC SAMPLE - not real market data")
    print(f"Rows: {len(sample)}")
    print("Missing values:")
    print(sample.isna().sum().to_string())
