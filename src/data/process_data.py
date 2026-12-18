"""Data preparation: reads the raw extract and writes the processed table."""

import csv
import os

RAW = "data/raw/transactions.csv"
PROCESSED = "data/processed/transactions.csv"


def process(raw_path: str = RAW, out_path: str = PROCESSED) -> int:
    """Drop rows with no amount, write the processed table, return the row count."""
    with open(raw_path, newline="") as fh:
        rows = [row for row in csv.DictReader(fh) if row["amount"]]
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    return len(rows)


def main() -> None:
    print(f"processed {process()} transactions")


if __name__ == "__main__":
    main()
