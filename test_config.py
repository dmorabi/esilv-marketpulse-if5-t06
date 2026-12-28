import pandas as pd
import pytest

from src.config import ASSETS, INSTRUMENTS
from src.data.quality import DataUnavailableError, check_prices


def test_two_different_instruments_and_one_benchmark():
    symbols = {asset["symbol"] for asset in ASSETS.values()}
    assert len(symbols) == 3
    assert set(ASSETS) == {*INSTRUMENTS, "benchmark"}


def test_missing_series_is_refused():
    prices = pd.DataFrame({"instrument_a": [1.0], "benchmark": [2.0]})
    with pytest.raises(DataUnavailableError, match=ASSETS["instrument_b"]["name"]):
        check_prices(prices)
