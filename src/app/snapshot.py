"""One result, calculated once and used by the terminal and the dashboard."""

from functools import lru_cache

from src.analytics.performance import (
    align_prices,
    calculate_base_100,
    calculate_gaps,
    calculate_returns,
    select_period,
)
from src.data.sample import load_sample_prices
from src.data.yahoo import fetch_yahoo_prices

SOURCES = {
    "yahoo": "Yahoo Finance",
    "sample": "SYNTHETIC SAMPLE - not real market data",
}
PERIODS = {1: "1 month", 3: "3 months", 6: "6 months", 12: "1 year"}


@lru_cache
def load_prices(source):
    """Load a source once, then keep it in memory."""
    return fetch_yahoo_prices() if source == "yahoo" else load_sample_prices()


def build_snapshot(source="yahoo", months=12):
    """Load, align and compare the three series."""
    prices = select_period(load_prices(source), months)
    aligned = align_prices(prices)
    returns = calculate_returns(aligned)
    return {
        "source": SOURCES[source],
        "period": PERIODS[months],
        "first_date": aligned.index[0],
        "last_date": aligned.index[-1],
        "common_dates": len(aligned),
        "removed_dates": len(prices) - len(aligned),
        "returns": returns,
        "gaps": calculate_gaps(returns),
        "base_100": calculate_base_100(aligned),
    }
