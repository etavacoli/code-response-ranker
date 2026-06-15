# Valid Parentheses — Evaluator Notes

## Prompt requirement
Return `True` only if every opening bracket has a matching closing bracket **in
the correct order**, supporting `()`, `[]`, and `{}`.

## Response A
```python
count = 0
for ch in s:
    if ch in "([{": count += 1
    elif ch in ")]}": count -= 1
return count == 0
```
This only counts opens against closes. It never checks that a closing bracket
matches the *most recent* opening bracket, and it never checks that the count
stays non-negative along the way. Two failures result:

- `"([)]"` returns `True` (count balances to 0) but is invalid — wrong nesting.
- `")("` returns `True` (count dips to -1 then back to 0) but is invalid — a
  closer appears before any opener.

Both are classic shortcuts an LLM takes when it pattern-matches "balanced
parentheses" to "count them."

## Response B
Uses a stack and a `closer -> opener` map. Pushes openers, and on each closer
checks the stack is non-empty and that the popped opener matches the type.
Returns `True` only if the stack is empty at the end. Handles type, order, and
the empty string correctly.

## Preference
**Response B.** Response A passes the simple/nested/balanced cases but fails the
two tests that actually distinguish bracket *matching* from bracket *counting*.
