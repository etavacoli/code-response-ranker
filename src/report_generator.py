"""Persist evaluation results as JSON reports and a CSV summary."""

import csv
import json
from pathlib import Path

# Project root = parent of the src/ directory. Keeps output paths stable
# regardless of where the CLI is launched from.
ROOT = Path(__file__).resolve().parents[1]
RESULTS_DIR = ROOT / "results"


def save_report(task_id, report):
    RESULTS_DIR.mkdir(exist_ok=True)
    output_path = RESULTS_DIR / f"{task_id}_result.json"
    with output_path.open("w") as f:
        json.dump(report, f, indent=2)
    return output_path


def save_summary_csv(reports):
    """Write one row per task summarizing pass rates, scores, and the winner."""
    RESULTS_DIR.mkdir(exist_ok=True)
    output_path = RESULTS_DIR / "summary.csv"

    fieldnames = [
        "task_id",
        "winner",
        "response_a_pass_rate",
        "response_b_pass_rate",
        "response_a_score",
        "response_b_score",
    ]

    with output_path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for report in reports:
            writer.writerow({
                "task_id": report["task_id"],
                "winner": report["winner"],
                "response_a_pass_rate": round(
                    report["test_results"]["A"]["pass_rate"], 2
                ),
                "response_b_pass_rate": round(
                    report["test_results"]["B"]["pass_rate"], 2
                ),
                "response_a_score": report["scores"]["A"]["total_score"],
                "response_b_score": report["scores"]["B"]["total_score"],
            })

    return output_path
