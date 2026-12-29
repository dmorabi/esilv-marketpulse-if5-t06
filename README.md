# MarketPulse IF5-T06

Final project for the MESIFI472326 course (Python, Git, Linux), ESILV A4.

**Question:** over one year, have two stocks outperformed or underperformed their common benchmark?

MarketPulse collects daily prices for two instruments and one benchmark, aligns the three series on the same dates and compares their performance in a web dashboard.

## Project scope

The question, the market choices, the assumptions and the backlog are in [docs/PROJECT_SCOPE.md](docs/PROJECT_SCOPE.md).

## Team

Roles are described in [TEAM.md](TEAM.md) and working rules in [CONTRIBUTING.md](CONTRIBUTING.md).

## Installation

Python 3.12 or later is required. On Linux, macOS or in a Codespace:

```bash
git clone https://github.com/dmorabi/esilv-marketpulse-if5-t06.git
cd esilv-marketpulse-if5-t06
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
```

On Windows, use `python -m venv .venv` and `.venv\Scripts\activate`.

## Usage

```bash
python -m src.app.dashboard                       # dashboard on http://127.0.0.1:8050
python -m src.app.cli                             # terminal, Yahoo Finance, 1 year
python -m src.app.cli --source sample --months 3  # terminal, offline sample
```

On Linux, `bash scripts/run_dashboard.sh` also starts the dashboard.

## Tests

```bash
ruff check .
ruff format --check .
python -m pytest -q
```

On Linux, `bash scripts/check.sh` runs the three commands. GitHub Actions runs them on each Pull Request. The tests never use the network.

## Structure

```text
src/config.py       benchmark and instruments
src/data/           Yahoo Finance, offline sample and data checks
src/analytics/      alignment, returns, base 100 and gaps
src/app/            snapshot, terminal, chart and dashboard
data/sample/        synthetic prices
tests/              automated tests
scripts/            launch, checks and sample creation
.github/workflows/  continuous integration
```

## Data and limits

- Real prices come from Yahoo Finance through `yfinance`, a community library. The service can be temporarily unavailable.
- The offline sample is synthetic. It is made by `scripts/make_sample.py` and must not be read as market data.
- Prices are adjusted for splits and dividends. The S&P 500 index does not include dividends, which slightly favours the two stocks.
- Only dates with a price for the three series are compared.
- Bloomberg is not used, because the team has no authorised access.
