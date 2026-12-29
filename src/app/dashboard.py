"""MarketPulse interactive dashboard."""

from dash import Dash, Input, Output, dcc, html

from src.app.charts import METRICS, create_figure
from src.app.snapshot import PERIODS, SOURCES, build_snapshot
from src.config import ASSETS
from src.data.quality import DataUnavailableError

PAGE_STYLE = {
    "fontFamily": "Segoe UI, Arial, sans-serif",
    "maxWidth": "1000px",
    "margin": "0 auto",
    "padding": "24px",
    "color": "#1f2328",
}
ROW_STYLE = {
    "display": "flex",
    "gap": "16px",
    "flexWrap": "wrap",
    "marginBottom": "16px",
}
CARD_STYLE = {
    "flex": "1",
    "minWidth": "200px",
    "padding": "16px",
    "border": "1px solid #d0d7de",
    "borderRadius": "8px",
}
MESSAGE_STYLE = {
    "padding": "16px",
    "backgroundColor": "#fff8c5",
    "borderRadius": "8px",
}


def create_control(label, name, options, value):
    """Create a labelled list."""
    choices = [{"label": text, "value": key} for key, text in options.items()]
    dropdown = dcc.Dropdown(id=name, options=choices, value=value, clearable=False)
    return html.Div([html.Label(label, htmlFor=name), dropdown], style={"flex": "1"})


def create_card(role, snapshot):
    """Show the return of one series, and its gap for an instrument."""
    asset = ASSETS[role]
    detail = "Benchmark"
    if role in snapshot["gaps"]:
        detail = f"{snapshot['gaps'][role]:+.2f} points vs benchmark"
    return html.Div(
        [
            html.Div(f"{asset['name']} ({asset['symbol']})"),
            html.Div(
                f"{snapshot['returns'][role]:+.2f}%",
                style={"fontSize": "28px", "fontWeight": "bold"},
            ),
            html.Div(detail),
        ],
        style=CARD_STYLE,
    )


def update_content(source, months, metric):
    """Rebuild the page when the user changes a control."""
    try:
        snapshot = build_snapshot(source, months)
    except DataUnavailableError as error:
        message = f"{error} Choose the synthetic sample or try again later."
        return html.Div(message, style=MESSAGE_STYLE)

    content = [
        html.P(
            f"Source: {snapshot['source']} | {snapshot['first_date']:%Y-%m-%d} to "
            f"{snapshot['last_date']:%Y-%m-%d} | Daily data | "
            f"{snapshot['common_dates']} common dates"
        ),
        html.Div([create_card(role, snapshot) for role in ASSETS], style=ROW_STYLE),
        dcc.Graph(
            figure=create_figure(snapshot["base_100"], snapshot["source"], metric)
        ),
    ]
    if snapshot["removed_dates"]:
        warning = (
            f"Incomplete data: {snapshot['removed_dates']} date(s) removed "
            "because at least one price was missing."
        )
        content.insert(1, html.P(warning, style=MESSAGE_STYLE))
    return content


def create_app():
    """Create the page and connect the controls."""
    app = Dash(__name__, title="MarketPulse")
    names = [asset["name"] for asset in ASSETS.values()]
    app.layout = html.Div(
        [
            html.H1("MarketPulse"),
            html.P(f"{names[0]} and {names[1]} compared with the {names[2]}"),
            html.Div(
                [
                    create_control("Data source", "source", SOURCES, "yahoo"),
                    create_control("Period", "months", PERIODS, 12),
                    create_control("Metric", "metric", METRICS, "base_100"),
                ],
                style=ROW_STYLE,
            ),
            dcc.Loading(html.Div(id="content")),
        ],
        style=PAGE_STYLE,
    )
    app.callback(
        Output("content", "children"),
        Input("source", "value"),
        Input("months", "value"),
        Input("metric", "value"),
    )(update_content)
    return app


if __name__ == "__main__":
    create_app().run(host="127.0.0.1", port=8050, debug=False)
