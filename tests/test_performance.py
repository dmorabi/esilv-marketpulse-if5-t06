import pandas as pd
import pytest

from src.analytics.performance import (
    align_prices,
    calculate_base_100,
    calculate_gaps,
    calculate_returns,
    select_period,
)
from src.data.quality import DataUnavailableError


@pytest.fixture
def prices():
    """Small table with known results and one missing value."""
    return pd.DataFrame(
        {
            "instrument_a": [50.0, 55.0, 60.0],
            "instrument_b": [200.0, None, 190.0],
            "benchmark": [1000.0, 1050.0, 1100.0],
        },
        index=pd.to_datetime(["2025-01-01", "2025-01-02", "2025-01-03"]),
    )


def test_alignment_removes_dates_with_a_missing_price(prices):
    aligned = align_prices(prices)
    assert list(aligned.index.day) == [1, 3]


def test_series_without_common_dates_are_refused(prices):
    prices["benchmark"] = [None, 1050.0, None]
    with pytest.raises(DataUnavailableError):
        align_prices(prices)


def test_returns_and_gaps(prices):
    returns = calculate_returns(align_prices(prices))
    gaps = calculate_gaps(returns)
    assert returns["instrument_a"] == pytest.approx(20)
    assert returns["instrument_b"] == pytest.approx(-5)
    assert returns["benchmark"] == pytest.approx(10)
    assert gaps["instrument_a"] == pytest.approx(10)
    assert gaps["instrument_b"] == pytest.approx(-15)


def test_base_100_starts_at_100(prices):
    base_100 = calculate_base_100(align_prices(prices))
    assert list(base_100.iloc[0]) == [100, 100, 100]
    assert base_100["instrument_a"].iloc[-1] == pytest.approx(120)


def test_period_selection():
    dates = pd.date_range("2025-01-01", "2025-12-31")
    prices = pd.DataFrame({"benchmark": range(len(dates))}, index=dates)
    selected = select_period(prices, months=3)
    assert selected.index[0] == pd.Timestamp("2025-09-30")
