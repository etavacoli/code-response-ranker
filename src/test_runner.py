"""Run every test case for a candidate response, one subprocess per case."""

import json
import subprocess
import sys
from pathlib import Path

# Resolve the worker by location so the runner works from any working directory.
WORKER_PATH = Path(__file__).resolve().parent / "worker.py"


def build_payload(task, test_case):
    """Turn a test case into the JSON payload the worker expects."""
    if task.get("type") == "class_sequence":
        return {
            "type": "class_sequence",
            "constructor": test_case.get("constructor", []),
            "operations": test_case["operations"],
        }
    return test_case["input"]


def run_single_case(task, response_path, test_case, timeout_seconds=3):
    entry_point = task["entry_point"]
    expected = test_case["expected"]
    payload = build_payload(task, test_case)

    try:
        completed = subprocess.run(
            [
                sys.executable,
                str(WORKER_PATH),
                str(response_path),
                entry_point,
                json.dumps(payload),
            ],
            capture_output=True,
            text=True,
            timeout=timeout_seconds,
        )

        if completed.returncode != 0:
            return {
                "test_name": test_case["name"],
                "passed": False,
                "expected": expected,
                "actual": None,
                "error": completed.stderr.strip() or "Non-zero exit code",
            }

        result = json.loads(completed.stdout)

        if result["status"] != "passed_execution":
            return {
                "test_name": test_case["name"],
                "passed": False,
                "expected": expected,
                "actual": None,
                "error": result["error"],
            }

        actual = result["output"]
        return {
            "test_name": test_case["name"],
            "passed": actual == expected,
            "expected": expected,
            "actual": actual,
            "error": None,
        }

    except subprocess.TimeoutExpired:
        return {
            "test_name": test_case["name"],
            "passed": False,
            "expected": expected,
            "actual": None,
            "error": f"Timeout after {timeout_seconds}s",
        }


def run_tests_for_response(task, response_path):
    results = [
        run_single_case(task, response_path, test_case)
        for test_case in task["test_cases"]
    ]

    passed = sum(1 for r in results if r["passed"])
    total = len(results)

    return {
        "response_path": str(response_path),
        "passed": passed,
        "total": total,
        "pass_rate": passed / total if total > 0 else 0,
        "test_results": results,
    }
