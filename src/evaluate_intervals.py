
"""Evaluate conformal prediction interval coverage."""

from pathlib import Path

import pandas as pd

from src.features import (
    prepare_cocomo_features,
    prepare_desharnais_features,
)
from src.prediction_intervals import evaluate_prediction_intervals


ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data" / "raw"
RESULTS_DIR = ROOT / "results"


def main():
    """Evaluate prediction intervals on both datasets."""

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    datasets = {
        "COCOMO81": (
            pd.read_csv(DATA_DIR / "cocomo81.csv"),
            prepare_cocomo_features,
        ),
        "Desharnais": (
            pd.read_csv(DATA_DIR / "desharnais.csv"),
            prepare_desharnais_features,
        ),
    }

    coverage_levels = [0.50, 0.80, 0.90]
    summaries = []

    for dataset_name, (data, prepare_features) in datasets.items():
        X, y = prepare_features(data)

        for coverage in coverage_levels:
            summary, predictions, model = (
                evaluate_prediction_intervals(
                    X,
                    y,
                    dataset_name,
                    coverage=coverage,
                )
            )

            summaries.append(summary)

            prediction_file = (
                f"{dataset_name.lower()}_"
                f"{int(coverage * 100)}_predictions.csv"
            )

            predictions.to_csv(
                RESULTS_DIR / prediction_file,
                index=False,
            )

            print(
                f"{dataset_name} | "
                f"Nominal: {coverage:.0%} | "
                f"Actual: {summary['actual_coverage']:.1%} | "
                f"Width: {summary['average_interval_width']:.2f}"
            )

    results = pd.DataFrame(summaries)

    results.to_csv(
        RESULTS_DIR / "week4_coverage_results.csv",
        index=False,
    )

    results.to_markdown(
        RESULTS_DIR / "week4_coverage_results.md",
        index=False,
    )

    print("\nCoverage results:")
    print(results.to_string(index=False))


if __name__ == "__main__":
    main()
