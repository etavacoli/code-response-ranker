def two_sum(nums, target):
    # The inner loop starts at 0, so it can pair an element with itself
    # (i == j). Whenever 2 * nums[i] == target it returns [i, i] instead of
    # finding two distinct indices.
    for i in range(len(nums)):
        for j in range(len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]
    return []
