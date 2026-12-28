from src.config import ASSETS
from src.data.sample import load_sample_prices


def test_sample_contains_the_three_series_over_one_year():
    prices = load_sample_prices()
    assert list(prices.columns) == list(ASSETS)
    assert (prices.index[-1] - prices.index[0]).days >= 360
