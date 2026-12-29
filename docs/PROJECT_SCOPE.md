# Project scope

## Team and status

| Item | Value |
| --- | --- |
| Team | IF5-T06 |
| Team contact | Daniel Morabi (@dmorabi) |
| Repository | https://github.com/dmorabi/esilv-marketpulse-if5-t06 |
| Members and roles | [TEAM.md](../TEAM.md) |
| First version of this scope | 28 December 2026 |
| Instructor validation | Pending |

## Financial question

Over the last year, did Nvidia and Microsoft perform better or worse than the S&P 500, and which of the two was further from the index?

Both companies are large US technology stocks. Comparing them with a broad index shows how much of their performance goes beyond the general market.

**Audience:** a student or an individual investor who wants a simple comparison, not investment advice.

## Market choices

| Role | Name | Yahoo symbol | Listing | Link with the benchmark |
| --- | --- | --- | --- | --- |
| Benchmark | S&P 500 | ^GSPC | US index, not directly traded | Reference |
| Instrument A | NVIDIA Corporation | NVDA | Nasdaq | Member of the S&P 500 |
| Instrument B | Microsoft Corporation | MSFT | Nasdaq | Member of the S&P 500 |

Apple is excluded, as required by the course.

**Source:** Yahoo Finance, through the `yfinance` library. It needs no account, but the service can be temporarily unavailable.

## Data assumptions

- **Period:** last 12 months, identical for the three series.
- **Frequency:** daily.
- **Price used:** close adjusted for splits and dividends (`auto_adjust=True`).
- **Known bias:** ^GSPC is a price index without dividends, while the adjusted stock prices include them. This slightly favours the two stocks.
- **Non-trading days:** no price is created for weekends or holidays.
- **Missing values:** a date is kept only if the three series have a price. The number of removed dates is displayed.
- **Currency:** the two stocks and the index are quoted on the US market, so no currency conversion is done.

## Indicators and charts

- Return over the period for each series, in percent.
- Performance gap of each instrument against the benchmark, in percentage points.
- Chart of the three series in base 100, starting at 100 on the first common date.

## Dashboard

One page, from top to bottom:

1. Title, benchmark, instruments, source, dates and frequency.
2. Three controls: data source, period (1, 3, 6 or 12 months) and metric.
3. Three cards with the returns and the gaps.
4. The comparison chart.

A clear message replaces the page content if data is unavailable, and a warning appears if dates were removed.

## Backlog

| Issue | Task | Developer | Reviewer |
| --- | --- | --- | --- |
| #1 | Repository rules and project base | @dmorabi | @mbennas11 |
| #2 | Offline sample | @dmorabi | @manongay |
| #3 | Analytics for three series | @dmorabi | @manongay |
| #4 | Yahoo Finance prices | @mbennas11 | @manongay |
| #5 | Terminal comparison | @AuraPrisme2806 | @dmorabi |
| #6 | Project scope | @manongay | @dmorabi |
| #7 | Automatic checks (CI) | @manongay | @dmorabi |
| #8 | Shared snapshot and data errors | @dmorabi | @AuraPrisme2806 |
| #9 | Three-series chart | @Gaspou22300 | @dmorabi |
| #10 | Interactive dashboard | @lina-042 | @lina-042 |
| #11 | Installation from scratch | @dmorabi | @manongay |
| #12 | Final version | @dmorabi | @Gaspou22300 |

The table shows who did and approved each task. Some tasks changed hands during the project, see the [team report](TEAM_REPORT.md).

The acceptance criteria are written in each Issue.

## Run and test

```bash
python -m pip install -r requirements-dev.txt
python -m src.app.dashboard
python -m pytest -q
ruff check .
ruff format --check .
```

These commands work once the related tasks are merged.

## Risks and dependencies

- Yahoo Finance can be unavailable: an offline sample keeps the application usable.
- The offline sample is synthetic. It is always labelled and never presented as market data.
- Some members may have no Codespaces quota left: every command also works on a personal computer.

## Out of scope

- Bloomberg: no authorised access for this project.
- Volatility, drawdown, correlation and Sharpe ratio.
- Deployment, containers and user accounts.
- Investment advice or forecasts.
