"""Charts built from the base 100 table."""

import plotly.graph_objects as go

from src.analytics.performance import align_prices, calculate_base_100
from src.config import ASSETS, INSTRUMENTS
from src.data.sample import load_sample_prices

COLORS = {"instrument_a": "#1f6feb", "instrument_b": "#d9730d", "benchmark": "#57606a"}
METRICS = {
    "base_100": "Base 100",
    "gap": "Gap vs benchmark (base 100 points)",
}


def create_figure(base_100, source, metric="base_100"):
    """Plot the three series, or the gap of each instrument."""
    if metric == "gap":
        table = base_100[INSTRUMENTS].sub(base_100["benchmark"], axis=0)
        reference = 0
    else:
        table = base_100
        reference = 100

    figure = go.Figure()
    for role in table.columns:
        figure.add_trace(
            go.Scatter(
                x=table.index,
                y=table[role],
                name=ASSETS[role]["name"],
                line={"color": COLORS[role], "width": 2},
                hovertemplate="%{y:.2f}",
            )
        )
    figure.add_hline(y=reference, line_dash="dot", line_color="#8b949e")
    figure.update_layout(
        title=f"{METRICS[metric]}, {source}",
        yaxis_title=METRICS[metric],
        template="plotly_white",
        hovermode="x unified",
        legend={"orientation": "h", "y": -0.15},
    )
    return figure


if __name__ == "__main__":
    sample = calculate_base_100(align_prices(load_sample_prices()))
    create_figure(sample, "SYNTHETIC SAMPLE").show()
