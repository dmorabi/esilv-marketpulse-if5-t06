"""These tests replace Yahoo Finance, so they never use the network."""

import pandas as pd
import pytest

from src.config import ASSETS
from src.data import yahoo
from src.data.quality import DataUnavailableError


class FakeTicker:
    def __init__(self, symbol):
        self.symbol = symbol

    def history(self, **options):
        assert options == {"period": "1y", "interval": "1d", "auto_adjust": True}
        dates = pd.date_range("2025-01-02", periods=3, tz="America/New_York")
        return pd.DataFrame({"Close": [1.0, 2.0, 3.0]}, index=dates)


def test_yahoo_prices_use_the_common_format(monkeypatch):
    monkeypatch.setattr(yahoo.yf, "Ticker", FakeTicker)
    prices = yahoo.fetch_yahoo_prices()
    assert list(prices.columns) == list(ASSETS)
    assert prices.index[0] == pd.Timestamp("2025-01-02")


def test_empty_answer_gives_a_clear_error(monkeypatch):
    monkeypatch.setattr(FakeTicker, "history", lambda self, **_: pd.DataFrame())
    monkeypatch.setattr(yahoo.yf, "Ticker", FakeTicker)
    with pytest.raises(DataUnavailableError, match="returned no data"):
        yahoo.fetch_yahoo_prices()


def test_network_failure_gives_a_clear_error(monkeypatch):
    def fail(symbol):
        raise ConnectionError("no network")

    monkeypatch.setattr(yahoo.yf, "Ticker", fail)
    with pytest.raises(DataUnavailableError, match="unavailable"):
        yahoo.fetch_yahoo_prices()
