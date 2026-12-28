"""Checks shared by every data source."""

from src.config import ASSETS


class DataUnavailableError(Exception):
    """Raised when a source cannot provide the three series."""


def check_prices(prices):
    """Check that the three series are present and not empty."""
    for role, asset in ASSETS.items():
        if role not in prices.columns or prices[role].dropna().empty:
            raise DataUnavailableError(f"No price available for {asset['name']}.")
    return prices[list(ASSETS)].sort_index()
