"""Pick a winner between two scored responses and explain the choice."""


def choose_winner(score_a, score_b):
    if score_a["total_score"] > score_b["total_score"]:
        return "A"
    if score_b["total_score"] > score_a["total_score"]:
        return "B"
    return "Tie"


def _failed_test_names(results):
    return [r["test_name"] for r in results["test_results"] if not r["passed"]]


def generate_basic_justification(winner, results_a, results_b, score_a, score_b):
    """Produce a short, evidence-based justification for the ranking.

    The justification leans on the most concrete signal available: which
    edge-case tests the losing response failed. This mirrors how a human
    evaluator explains a preference ("B is better because A breaks on X").
    """
    if winner == "Tie":
        return (
            "Both responses received the same total score "
            f"({score_a['total_score']}). Further human review is recommended "
            "to break the tie on code quality and explanation."
        )

    losing_results = results_b if winner == "A" else results_a
    losing_letter = "B" if winner == "A" else "A"
    failed = _failed_test_names(losing_results)

    win_score = score_a["total_score"] if winner == "A" else score_b["total_score"]
    lose_score = score_b["total_score"] if winner == "A" else score_a["total_score"]

    if failed:
        return (
            f"Response {winner} is preferred (score {win_score} vs {lose_score}). "
            f"Response {losing_letter} failed these test cases: {failed}, "
            "which indicates missed edge cases or an incorrect approach."
        )

    return (
        f"Response {winner} is preferred (score {win_score} vs {lose_score}) "
        "based on a higher overall rubric score across correctness, edge-case "
        "handling, and code quality, even though both passed the automated tests."
    )
