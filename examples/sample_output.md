# Sample Output

## Single task

```text
$ python src/cli.py remove_duplicates
Task: remove_duplicates
Winner: Response B
  A: 4/5 tests, score 80.0
  B: 5/5 tests, score 93.0
Report saved to: results/remove_duplicates_result.json

Response B is preferred (score 93.0 vs 80.0). Response A failed these test
cases: ['order matters'], which indicates missed edge cases or an incorrect
approach.
```

## All tasks

```text
$ python src/cli.py --all
binary_search          winner: Response B  (A=74.43, B=93.0)
flatten_list           winner: Response B  (A=67.0, B=93.0)
is_palindrome          winner: Response B  (A=60.5, B=93.0)
lru_cache              winner: Response B  (A=60.5, B=93.0)
merge_sorted_lists     winner: Response B  (A=82.16, B=93.0)
remove_duplicates      winner: Response B  (A=80.0, B=93.0)
reverse_words          winner: Response B  (A=67.0, B=93.0)
two_sum                winner: Response B  (A=54.0, B=93.0)
valid_parentheses      winner: Response B  (A=74.43, B=93.0)
word_frequency         winner: Response B  (A=67.0, B=93.0)

Evaluated 10 tasks. Summary saved to: results/summary.csv
```

## Aggregate summary (results/summary.csv)

| task_id | winner | A pass rate | B pass rate | A score | B score |
| --- | --- | --- | --- | --- | --- |
| binary_search | B | 0.71 | 1.0 | 74.43 | 93.0 |
| flatten_list | B | 0.60 | 1.0 | 67.0 | 93.0 |
| is_palindrome | B | 0.50 | 1.0 | 60.5 | 93.0 |
| lru_cache | B | 0.50 | 1.0 | 60.5 | 93.0 |
| merge_sorted_lists | B | 0.83 | 1.0 | 82.16 | 93.0 |
| remove_duplicates | B | 0.80 | 1.0 | 80.0 | 93.0 |
| reverse_words | B | 0.60 | 1.0 | 67.0 | 93.0 |
| two_sum | B | 0.40 | 1.0 | 54.0 | 93.0 |
| valid_parentheses | B | 0.71 | 1.0 | 74.43 | 93.0 |
| word_frequency | B | 0.60 | 1.0 | 67.0 | 93.0 |

## Example JSON report (results/remove_duplicates_result.json)

```json
{
  "task_id": "remove_duplicates",
  "title": "Remove Duplicates While Preserving Order",
  "winner": "B",
  "scores": {
    "A": { "correctness": 32.0, "edge_cases": 20.0, "total_score": 80.0 },
    "B": { "correctness": 40.0, "edge_cases": 25.0, "total_score": 93.0 }
  },
  "justification": "Response B is preferred (score 93.0 vs 80.0). Response A failed these test cases: ['order matters']..."
}
```

(The real report file includes the full per-test breakdown and all rubric
dimensions; this is trimmed for readability.)
