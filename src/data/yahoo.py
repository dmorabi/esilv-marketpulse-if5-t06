"""Real daily prices from Yahoo Finance."""

import pandas as pd
import yfinance as yf

from src.config import ASSETS
from src.data.quality import DataUnavailableError, check_prices


def fetch_series(symbol):
    """Download one year of daily closes, adjusted for splits and dividends."""
    history = yf.Ticker(symbol).history(period="1y", interval="1d", auto_adjust=True)
    if history.empty:
        raise DataUnavailableError(f"Yahoo Finance returned no data for {symbol}.")
    closes = history["Close"]
    # Keep the trading day only, without time or time zone.
    closes.index = pd.to_datetime(closes.index.strftime("%Y-%m-%d"))
    return closes


def fetch_yahoo_prices():
    """Build one table with the three series."""
    try:
        series = {role: fetch_series(asset["symbol"]) for role, asset in ASSETS.items()}
    except DataUnavailableError:
        raise
    except Exception as error:
        raise DataUnavailableError(f"Yahoo Finance is unavailable: {error}") from error
    return check_prices(pd.DataFrame(series))


if __name__ == "__main__":
    for column, values in fetch_yahoo_prices().items():
        closes = values.dropna()
        print(
            f"{ASSETS[column]['name']}: {len(closes)} days, "
            f"last close {closes.iloc[-1]:.2f} on {closes.index[-1]:%Y-%m-%d}"
        )

