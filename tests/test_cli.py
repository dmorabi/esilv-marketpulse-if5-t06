from src.app.cli import format_report
from src.app.snapshot import build_snapshot
from src.config import ASSETS


def test_report_shows_the_three_series_and_the_removed_dates():
    report = format_report(build_snapshot("sample"))
    for asset in ASSETS.values():
        assert asset["name"] in report
    assert "(2 removed)" in report
    assert "SYNTHETIC SAMPLE" in report
