"""Training: fits the fraud cut-off on the processed table and writes the model."""

import csv
import os
import pickle

PROCESSED = "data/processed/transactions.csv"
MODEL = "models/model.pkl"


def fit(processed_path: str = PROCESSED) -> dict:
    """Fit the amount cut-off at the 95th percentile of the processed transactions."""
    with open(processed_path, newline="") as fh:
        amounts = sorted(float(row["amount"]) for row in csv.DictReader(fh))
    return {
        "model": "amount-threshold",
        "n_train": len(amounts),
        "threshold": amounts[int(len(amounts) * 0.95)],
        "version": "0.1.0",
    }


def main() -> None:
    model = fit()
    os.makedirs(os.path.dirname(MODEL), exist_ok=True)
    # A fixed protocol keeps the bytes identical across rebuilds (q6 compares them).
    with open(MODEL, "wb") as fh:
        pickle.dump(model, fh, protocol=4)
    print(f"trained the fraud model: threshold={model['threshold']}")


if __name__ == "__main__":
    main()
