# Evaluation Rubric

Each response is evaluated on a 100-point scale. Automated tests drive the
correctness and edge-case dimensions; the remaining dimensions are scored by a
human reviewer because they require judgment that tests cannot provide.

## Correctness — 40 points
Does the code produce the correct output for standard, expected cases?

## Edge-Case Handling — 25 points
Does the code handle empty inputs, duplicates, boundary values, unusual
ordering, and invalid cases when the prompt requires it?

## Instruction Following — 15 points
Does the response follow the prompt exactly? For example:
- Returns indices when indices are requested (not values)
- Preserves order when order preservation is required
- Uses the required function or class name
- Does not add unrequested behavior or change the contract

## Code Quality — 10 points
Is the code readable, maintainable, and reasonably efficient for the task?

## Explanation Quality — 10 points
If an explanation is provided, is it accurate, clear, and not misleading?
A confident explanation that misstates complexity or behavior is penalized.

## Preference Ranking
The preferred response is the one that better satisfies the prompt overall.
Correctness and edge-case handling usually outweigh style. When two responses
tie on automated tests, the ranking falls back to instruction-following and code
quality, and the tie is flagged for human review.
