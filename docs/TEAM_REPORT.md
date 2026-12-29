# Team report

## Result

MarketPulse compares Nvidia and Microsoft with the S&P 500 over one year of daily data. The three series are aligned on the same dates and shown in the terminal and in an interactive dashboard.

Result with Yahoo Finance data from 2025-12-30 to 2026-12-29 (251 common dates):

| Series | Return | Gap vs benchmark |
| --- | --- | --- |
| NVIDIA | -25.00% | -32.21 points |
| Microsoft | -4.47% | -11.68 points |
| S&P 500 | +7.21% | Benchmark |

Both stocks underperformed the index, and Nvidia was the further from it. These figures change each day with new prices.

- Project scope: [PROJECT_SCOPE.md](PROJECT_SCOPE.md)
- Installation, launch and tests: [README.md](../README.md)
- Checks: [GitHub Actions](https://github.com/dmorabi/esilv-marketpulse-if5-t06/actions)

## Contributions

| Issue | Topic | Developer | Approved by | Pull Request |
| --- | --- | --- | --- | --- |
| #1 | Repository rules and project base | @dmorabi | @mbennas11 | #13 |
| #2 | Offline sample | @dmorabi | @manongay | #18 |
| #3 | Analytics for three series | @dmorabi | @manongay | #17 |
| #4 | Yahoo Finance prices | @mbennas11 | @manongay | #14 |
| #5 | Terminal comparison | @AuraPrisme2806 | @dmorabi | #20 |
| #6 | Project scope | @manongay | @dmorabi | #15 |
| #7 | Automatic checks (CI) | @manongay | @dmorabi | #16 |
| #8 | Shared snapshot and data errors | @dmorabi | @AuraPrisme2806 | #19 |
| #9 | Three-series chart | @Gaspou22300 | @dmorabi | #21 |
| #10 | Interactive dashboard | @lina-042 | @lina-042 | #22 |
| #11 | Installation from scratch | @dmorabi | @manongay | #23 |
| #12 | Final version | @dmorabi | @Gaspou22300 | #24 |

For task 10, @lina-042 wrote the code, and @dmorabi tested it and opened the Pull Request.

## Difficulties

- **Task distribution:** several tasks changed hands because some depended on others and members were not available at the same time. The table above shows the final distribution.
- **Files added on the GitHub website:** the first upload lost the `src` and `tests` folders. We renamed the files before merging and then created each file with its full path.
- **Automatic checks:** an extra blank line at the end of a file had to be removed from the Yahoo Finance task to follow the formatting rules.
- **Yahoo Finance:** the service can be unavailable, so we added a clear error message and a labelled synthetic sample.

## Next steps

- Let the user choose other stocks and another benchmark.
- Use a total return index, so that dividends are counted for the three series.
- Add risk indicators such as volatility and drawdown.
