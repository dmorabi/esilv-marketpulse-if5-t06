import pandas as pd
import pytest

from src.app.charts import create_figure


@pytest.fixture
def base_100():
    return pd.DataFrame(
        {
            "instrument_a": [100.0, 120.0],
            "instrument_b": [100.0, 95.0],
            "benchmark": [100.0, 110.0],
        },
        index=pd.to_datetime(["2025-01-01", "2025-01-02"]),
    )


def test_base_100_chart_has_three_curves_starting_at_100(base_100):
    figure = create_figure(base_100, "Test data")
    assert [curve.y[0] for curve in figure.data] == [100, 100, 100]


def test_gap_chart_compares_each_instrument_with_the_benchmark(base_100):
    figure = create_figure(base_100, "Test data", "gap")
    assert [curve.y[-1] for curve in figure.data] == [10, -15]
