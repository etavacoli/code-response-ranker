"""Command-line entry point for the CodeRanker benchmark.

Usage:
    python src/cli.py <task_id>     # evaluate one task
    python src/cli.py --all         # evaluate every task and rebuild summary.csv

Examples:
    python src/cli.py remove_duplicates
    python src/cli.py --all
"""

import json
import os
import sys
from pathlib import Path

# Make sibling modules importable whether or not PYTHONPATH=src is set.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ranker import choose_winner, generate_basic_justification  # noqa: E402
from report_generator import save_report, save_summary_csv  # noqa: E402
from scorer import score_response  # noqa: E402
from test_runner import run_tests_for_response  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
TASKS_DIR = ROOT / "data" / "tasks"
RESPONSES_DIR = ROOT / "data" / "responses"


def load_task(task_id):
    task_path = TASKS_DIR / f"{task_id}.json"
    if not task_path.exists():
        raise FileNotFoundError(f"Task file not found: {task_path}")
    with task_path.open() as f:
        return json.load(f)


def list_task_ids():
    return sorted(p.stem for p in TASKS_DIR.glob("*.json"))


def evaluate_task(task_id, verbose=True):
    task = load_task(task_id)
    response_dir = RESPONSES_DIR / task_id

    results_a = run_tests_for_response(task, response_dir / "response_a.py")
    results_b = run_tests_for_response(task, response_dir / "response_b.py")

    score_a = score_response(results_a)
    score_b = score_response(results_b)

    winner = choose_winner(score_a, score_b)
    justification = generate_basic_justification(
        winner, results_a, results_b, score_a, score_b
    )

    report = {
        "task_id": task_id,
        "title": task["title"],
        "winner": winner,
        "scores": {"A": score_a, "B": score_b},
        "test_results": {"A": results_a, "B": results_b},
        "justification": justification,
    }

    output_path = save_report(task_id, report)

    if verbose:
        print(f"Task: {task_id}")
        print(f"Winner: Response {winner}")
        print(
            f"  A: {results_a['passed']}/{results_a['total']} tests, "
            f"score {score_a['total_score']}"
        )
        print(
            f"  B: {results_b['passed']}/{results_b['total']} tests, "
            f"score {score_b['total_score']}"
        )
        print(f"Report saved to: {output_path.relative_to(ROOT)}")
        print()
        print(justification)

    return report


def evaluate_all():
    reports = []
    for task_id in list_task_ids():
        report = evaluate_task(task_id, verbose=False)
        reports.append(report)
        print(
            f"{report['task_id']:<22} winner: Response {report['winner']}  "
            f"(A={report['scores']['A']['total_score']}, "
            f"B={report['scores']['B']['total_score']})"
        )

    summary_path = save_summary_csv(reports)
    print()
    print(f"Evaluated {len(reports)} tasks. Summary saved to: "
          f"{summary_path.relative_to(ROOT)}")
    return reports


def main():
    if len(sys.argv) != 2:
        print("Usage: python src/cli.py <task_id>")
        print("       python src/cli.py --all")
        print()
        print("Available tasks:")
        for task_id in list_task_ids():
            print(f"  {task_id}")
        sys.exit(1)

    arg = sys.argv[1]
    if arg == "--all":
        evaluate_all()
    else:
        evaluate_task(arg)


if __name__ == "__main__":
    main()
