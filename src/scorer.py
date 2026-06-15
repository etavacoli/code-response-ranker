"""Turn raw test results into a transparent rubric score.

Correctness and edge-case handling are derived directly from the automated test
pass rate. The remaining dimensions (instruction following, code quality,
explanation quality) are intentionally left as human-supplied inputs: automated
tests cannot judge whether an explanation lies about complexity or whether the
response ignored part of the prompt. The defaults below represent a neutral
"not yet manually reviewed" baseline.

Rubric (100 points total):
    correctness            40
    edge_cases             25
    instruction_following  15  (manual, default 12)
    code_quality           10  (manual, default 8)
    explanation_quality    10  (manual, default 8)
"""

DEFAULT_INSTRUCTION_FOLLOWING = 12
DEFAULT_CODE_QUALITY = 8
DEFAULT_EXPLANATION_QUALITY = 8


def score_response(test_summary, manual_scores=None):
    if manual_scores is None:
        manual_scores = {}

    pass_rate = test_summary["pass_rate"]

    correctness = round(pass_rate * 40, 2)
    edge_cases = round(pass_rate * 25, 2)

    instruction_following = manual_scores.get(
        "instruction_following", DEFAULT_INSTRUCTION_FOLLOWING
    )
    code_quality = manual_scores.get("code_quality", DEFAULT_CODE_QUALITY)
    explanation_quality = manual_scores.get(
        "explanation_quality", DEFAULT_EXPLANATION_QUALITY
    )

    total_score = (
        correctness
        + edge_cases
        + instruction_following
        + code_quality
        + explanation_quality
    )

    return {
        "correctness": correctness,
        "edge_cases": edge_cases,
        "instruction_following": instruction_following,
        "code_quality": code_quality,
        "explanation_quality": explanation_quality,
        "total_score": round(total_score, 2),
    }
