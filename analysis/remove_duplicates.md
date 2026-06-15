# Remove Duplicates — Evaluator Notes

## Prompt requirement
Remove duplicate values **while preserving the order of first occurrence.**

## Response A
```python
return list(set(nums))
```
`set()` removes duplicates but does not preserve order. The trap here is that
this passes most of the test cases by accident: for small non-negative integers,
CPython's set happens to iterate in ascending order, so `[1, 2, 1, 3, 2]` returns
`[1, 2, 3]` and looks correct. It only fails when the correct first-occurrence
order is *not* ascending, as in `[3, 1, 3, 2, 1]` (expected `[3, 1, 2]`).

This is a good example of why edge cases matter more than the happy path: a
reviewer skimming the output would see four green checks and miss the bug.

## Response B
```python
seen = set()
result = []
for num in nums:
    if num not in seen:
        seen.add(num)
        result.append(num)
return result
```
Tracks seen values in a set (O(1) membership) and appends to a result list,
preserving first-occurrence order at O(n) time.

## Preference
**Response B.** It satisfies both requirements; Response A satisfies only
duplicate removal and silently violates the ordering contract on the one test
designed to expose it.
