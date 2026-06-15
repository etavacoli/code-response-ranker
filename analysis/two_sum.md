# Two Sum — Evaluator Notes

## Prompt requirement
Return the indices of **two distinct** elements that sum to target; you may not
use the same element twice.

## Response A
```python
for i in range(len(nums)):
    for j in range(len(nums)):
        if nums[i] + nums[j] == target:
            return [i, j]
return []
```
The inner loop starts at `0` instead of `i + 1`, so it can pair an element with
itself. Whenever `2 * nums[i] == target`, it returns `[i, i]` — two uses of the
same element, which the prompt forbids.

- `[3, 2, 4], target 6` → returns `[0, 0]` (3 + 3) instead of `[1, 2]`.
- `[0, 4, 3, 0], target 0` → returns `[0, 0]` instead of `[0, 3]`.

It passes the cases where no element is half the target, which is exactly what
makes the bug easy to miss in a quick review.

## Response B
Single pass with a hash map of `value -> index`. For each element it checks
whether the complement has already been seen, guaranteeing two distinct indices
and O(n) time.

## Preference
**Response B.** Response A only got 2 of 5 — it violates the "distinct indices"
instruction, which is the core constraint of the task, not an edge case.
