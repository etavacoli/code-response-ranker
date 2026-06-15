def binary_search(nums, target):
    left = 0
    right = len(nums) - 1

    # Uses "left < right", so the loop exits before checking the case where
    # left == right. That misses single-element lists and the final boundary
    # element (e.g. searching for the last value).
    while left < right:
        mid = (left + right) // 2

        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1
