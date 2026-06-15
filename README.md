# CodeRanker: LLM Code Response Evaluation Benchmark

CodeRanker is a Python benchmark for evaluating and ranking AI-generated coding
responses. It compares two candidate responses to the same programming prompt
using unit tests, edge-case checks, rubric-based scoring, and written preference
justifications.

The project is built around a common problem in AI-assisted software
engineering: generated code can look correct while hiding subtle bugs,
incomplete assumptions, or misleading explanations. CodeRanker combines
automated test evidence with structured, human-style evaluation criteria to
produce transparent response rankings.

## Why I Built This

AI-generated code often passes a quick read while failing a real requirement —
it preserves the *value* of a list but not its *order*, returns the right type
on most inputs but not on the empty case, or "looks O(1)" while being O(n). I
wanted a small, honest harness for catching exactly those failures: run paired
responses against task-specific tests, score them on a fixed rubric, pick a
winner, and explain why.

## Features

- Runs candidate code against task-specific test cases in an isolated subprocess
  with a timeout (so crashing or infinite-looping code can't take down the tool)
- Compares Response A vs Response B and selects a winner
- Scores correctness, edge cases, instruction-following, code quality, and
  explanation quality on a 100-point rubric
- Produces structured JSON reports plus a `summary.csv` across all tasks
- Generates written justifications grounded in which tests the loser failed
- Supports both function tasks and stateful class tasks (e.g. `LRUCache`)
- Ships 10 benchmark tasks covering lists, strings, dictionaries, search, and
  data structures

## Example

> **Prompt:** Write a function `remove_duplicates(nums)` that removes duplicate
> values while preserving first-occurrence order.

**Response A** uses `list(set(nums))`, which removes duplicates but does not
guarantee order. **Response B** tracks seen values in a set and appends to a
result list, preserving order.

```text
Task: remove_duplicates
Winner: Response B
  A: 4/5 tests, score 80.0
  B: 5/5 tests, score 93.0

Response B is preferred (score 93.0 vs 80.0). Response A failed these test
cases: ['order matters'], which indicates missed edge cases or an incorrect
approach.
```

Response A passes the easy cases because small-integer sets happen to iterate in
ascending order — but it fails the order-sensitive case `[3, 1, 3, 2, 1]`, which
is exactly the kind of subtle bug this benchmark is designed to surface.

## Project Structure

```text
code-response-ranker/
├── README.md
├── rubric.md
├── requirements.txt
├── .gitignore
├── data/
│   ├── tasks/            # one JSON file per task (prompt + test cases + rubric)
│   └── responses/        # response_a.py / response_b.py per task
├── src/
│   ├── worker.py            # runs one response in an isolated subprocess
│   ├── test_runner.py       # runs all test cases for a response
│   ├── scorer.py            # converts test results into rubric scores
│   ├── ranker.py            # picks a winner and writes a justification
│   ├── report_generator.py  # saves JSON reports + summary.csv
│   └── cli.py               # command-line entry point
├── results/             # generated JSON reports + summary.csv
├── analysis/            # human evaluator notes for selected tasks
└── examples/
    └── sample_output.md
```

## Running the Project

No third-party packages are required for the core benchmark.

```bash
git clone https://github.com/etavacoli/code-response-ranker.git
cd code-response-ranker

# Evaluate a single task
python src/cli.py remove_duplicates

# Evaluate every task and rebuild results/summary.csv
python src/cli.py --all
```

You can run the commands from the project root. (If you prefer, `PYTHONPATH=src
python src/cli.py remove_duplicates` also works — but `cli.py` already wires up
its own import path.)

## How It Works

1. `cli.py` loads a task's JSON definition and its two response files.
2. For each test case, `test_runner.py` launches `worker.py` in a subprocess,
   imports the candidate file, calls the entry point, and captures the output
   (or any error / timeout).
3. `scorer.py` converts the pass rate into correctness and edge-case points and
   adds rubric points for the human-judged dimensions.
4. `ranker.py` selects the higher-scoring response and writes a justification
   that names the specific tests the losing response failed.
5. `report_generator.py` saves a per-task JSON report and an aggregate CSV.

## Evaluation Rubric

Responses are scored across:

- **Correctness** (40) — derived from the automated test pass rate
- **Edge-case handling** (25) — derived from the automated test pass rate
- **Instruction following** (15) — manual
- **Code quality** (10) — manual
- **Explanation quality** (10) — manual
- **Efficiency** — considered under code quality when the prompt implies a
  complexity requirement (e.g. the O(1) LRU cache)

See [`rubric.md`](rubric.md) for the full rubric.

## Current Benchmark Tasks

| Task | Subtle bug planted in Response A |
| --- | --- |
| Remove duplicates while preserving order | uses `set()`, drops order |
| Valid parentheses | counts brackets, ignores type/order (`([)]`) |
| Binary search | `while left < right`, misses first/last element |
| Two sum | reuses the same index (`i == j`) |
| Word frequency | lowercases but never strips punctuation |
| Reverse words | splits on `" "`, keeps extra spaces |
| Merge sorted lists | uses `sorted(set(...))`, drops duplicates |
| Flatten nested list | flattens only one level deep |
| Palindrome check | ignores case but not non-alphanumeric chars |
| LRU cache | `get` doesn't update recency |

## Limitations

This project does not claim to fully automate human judgment. Some evaluation
dimensions — instruction-following, code quality, and explanation quality —
still benefit from manual review, and CodeRanker keeps those explicitly
separate from the automated test evidence rather than faking a score. The
subprocess isolation provides a timeout and crash containment, but it is not a
security sandbox for genuinely untrusted code.

## Future Improvements

- Add Java and C response evaluation via language-specific runners
- Add static analysis and complexity checks
- Stronger sandboxing for untrusted code
- Expand the benchmark set and add more "subtly wrong" responses
- A small web dashboard for reviewing response pairs side by side
