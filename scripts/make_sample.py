"""Create the synthetic sample. The fixed seed always gives the same file."""

import csv
import random
from datetime import date, timedelta
from pathlib import Path

OUTPUT = Path(__file__).resolve().parents[1] / "data" / "sample" / "prices.csv"

# Starting value, average daily move and typical daily variation.
SERIES = {
    "instrument_a": (100.0, 0.0012, 0.020),
    "instrument_b": (100.0, 0.0006, 0.012),
    "benchmark": (1000.0, 0.0005, 0.007),
}
# Values removed on purpose to test missing data.
MISSING = {("2025-03-12", "instrument_b"), ("2025-08-20", "instrument_a")}


def main():
    generator = random.Random(42)
    values = {name: start for name, (start, _, _) in SERIES.items()}
    day = date(2025, 1, 1)
    with open(OUTPUT, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(["date", *SERIES])
        while day <= date(2025, 12, 31):
            if day.weekday() < 5:
                row = [day.isoformat()]
                for name, (_, drift, noise) in SERIES.items():
                    values[name] *= 1 + generator.gauss(drift, noise)
                    missing = (day.isoformat(), name) in MISSING
                    row.append("" if missing else f"{values[name]:.2f}")
                writer.writerow(row)
            day += timedelta(days=1)


if __name__ == "__main__":
    main()
