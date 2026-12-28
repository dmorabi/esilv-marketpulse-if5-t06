"""Terminal comparison of the three series."""

import argparse

from src.app.snapshot import PERIODS, SOURCES, build_snapshot
from src.config import ASSETS
from src.data.quality import DataUnavailableError


def format_report(snapshot):
    """Write the snapshot as text."""
    lines = [
        "=== MarketPulse ===",
        f"Source: {snapshot['source']}",
        f"Period: {snapshot['period']}, {snapshot['first_date']:%Y-%m-%d} "
        f"to {snapshot['last_date']:%Y-%m-%d}, daily",
        f"Common dates: {snapshot['common_dates']} "
        f"({snapshot['removed_dates']} removed)",
        "",
    ]
    for role, asset in ASSETS.items():
        line = f"{asset['name']:<10} return {snapshot['returns'][role]:+.2f}%"
        if role in snapshot["gaps"]:
            line += f", gap vs benchmark {snapshot['gaps'][role]:+.2f} points"
        lines.append(line)
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Compare two stocks with an index.")
    parser.add_argument("--source", choices=SOURCES, default="yahoo")
    parser.add_argument("--months", type=int, choices=PERIODS, default=12)
    options = parser.parse_args()
    try:
        print(format_report(build_snapshot(options.source, options.months)))
    except DataUnavailableError as error:
        raise SystemExit(f"{error}\nTry again with: --source sample") from error


if __name__ == "__main__":
    main()
