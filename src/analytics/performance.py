"""Calculations on the three series, independent from the data source."""

import pandas as pd

from src.config import INSTRUMENTS
from src.data.quality import DataUnavailableError


def align_prices(prices):
    """Keep only the dates where the three series have a price."""
    aligned = prices.dropna()
    if len(aligned) < 2:
        raise DataUnavailableError("Not enough common dates to compare the series.")
    return aligned


def select_period(prices, months):
    """Keep the last months of data."""
    start = prices.index[-1] - pd.DateOffset(months=months)
    return prices[prices.index >= start]


def calculate_returns(prices):
    """Return of each series over the period, in percent."""
    return (prices.iloc[-1] / prices.iloc[0] - 1) * 100


def calculate_base_100(prices):
    """Rescale each series to 100 on the first common date."""
    return prices / prices.iloc[0] * 100


def calculate_gaps(returns):
    """Gap of each instrument against the benchmark, in percentage points."""
    return returns[INSTRUMENTS] - returns["benchmark"]
