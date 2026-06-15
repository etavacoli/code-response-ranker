# LRU Cache — Evaluator Notes

## Prompt requirement
`get` returns the value or -1 **and counts as a use**; `put` inserts/updates and
counts as a use; on overflow, evict the **least recently used** key. Both O(1).

## Response A
```python
def get(self, key):
    if key not in self.cache:
        return -1
    return self.cache[key]   # never calls move_to_end
```
The implementation is built on `OrderedDict` and looks complete — `put` even
calls `move_to_end` on updates. But `get` reads the value without marking the
key as recently used. That means a key you just read is still treated as "old"
and can be evicted next, which violates the definition of LRU.

This is the most instructive bug in the benchmark because it is **semantic, not
syntactic**: the code runs, returns plausible values, and only diverges on
sequences where a `get` should have protected a key from eviction.

- "standard eviction sequence": after `get(1)`, key 1 should survive the next
  `put`; under Response A it gets evicted, so a later `get(1)` returns the wrong
  value.
- "update keeps recency": same failure mode through a `put`-then-`get` mix.

It passes the capacity-1 case (recency is irrelevant when only one key fits) and
the plain miss case (`get` on an absent key), which is why pure happy-path
testing would call it correct.

## Response B
Identical structure, but `get` calls `self.cache.move_to_end(key)` before
returning. Recency is now updated on both reads and writes; eviction uses
`popitem(last=False)` to drop the true LRU key. All operations are O(1).

## Preference
**Response B.** The two responses are nearly identical on the page — one line
apart — but that line is the entire correctness of an LRU cache. This is the kind
of difference an evaluator has to reason about behaviorally, not by reading.
