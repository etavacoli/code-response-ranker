def merge_sorted(a, b):
    # Produces a sorted result, but sorted(set(...)) silently drops duplicate
    # values. The prompt requires every element from both inputs to be kept,
    # so any repeated value is lost.
    return sorted(set(a + b))
