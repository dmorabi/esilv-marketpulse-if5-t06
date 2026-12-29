from src.app import dashboard
from src.data.quality import DataUnavailableError


def test_page_shows_a_card_for_each_series_and_the_missing_dates():
    content = str(dashboard.update_content("sample", 12, "base_100"))
    for asset in dashboard.ASSETS.values():
        assert f"{asset['name']} ({asset['symbol']})" in content
    assert "Incomplete data: 2 date(s) removed" in content


def test_unavailable_data_gives_a_message(monkeypatch):
    def fail(source, months):
        raise DataUnavailableError("Yahoo Finance is unavailable.")

    monkeypatch.setattr(dashboard, "build_snapshot", fail)
    content = str(dashboard.update_content("yahoo", 12, "base_100"))
    assert "Yahoo Finance is unavailable." in content


def test_app_can_be_created():
    assert dashboard.create_app().title == "MarketPulse"
