# Evaluator Notes

These are written, human-style evaluations for a selection of benchmark tasks.
They explain *why* a response was preferred — the kind of judgment the automated
score alone cannot capture (subtle bugs, instruction-following failures, and
explanations that would be misleading if a model had written one).

- [remove_duplicates](remove_duplicates.md) — order lost by `set()`; passes the
  happy path by accident
- [valid_parentheses](valid_parentheses.md) — counting vs. matching brackets
- [two_sum](two_sum.md) — reuses the same index, violating "distinct" constraint
- [lru_cache](lru_cache.md) — a one-line semantic bug: `get` doesn't update
  recency
