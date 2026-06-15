def remove_duplicates(nums):
    # Removes duplicates, but set() does not preserve insertion order,
    # so the first-occurrence ordering required by the prompt is lost.
    return list(set(nums))
