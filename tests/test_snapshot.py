import pytest

from src.app import snapshot
from src.data.quality import DataUnavailableError


def test_shorter_period_starts_later_and_at_100():
    year = snapshot.build_snapshot("sample", 12)
    month = snapshot.build_snapshot("sample", 1)
    assert month["first_date"] > year["first_date"]
    assert list(month["base_100"].iloc[0]) == [100, 100, 100]


def test_removed_dates_are_counted():
    assert snapshot.build_snapshot("sample", 12)["removed_dates"] == 2


def test_sample_is_labelled_as_synthetic():
    assert "SYNTHETIC" in snapshot.build_snapshot("sample")["source"]


def test_unavailable_source_is_not_replaced_silently(monkeypatch):
    def fail():
        raise DataUnavailableError("Yahoo Finance is unavailable")

    snapshot.load_prices.cache_clear()
    monkeypatch.setattr(snapshot, "fetch_yahoo_prices", fail)
    with pytest.raises(DataUnavailableError):
        snapshot.build_snapshot("yahoo")
