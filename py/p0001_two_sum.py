def two_sum(nums: list[int], target: int) -> list[int]:
    """TwoSum 返回 nums 中和为 target 的两个元素的下标。
    时间复杂度 O(n)，空间复杂度 O(n)。
    """
    lookup = {}
    for i, num in enumerate(nums):
        want = target - num
        if want in lookup:
            return [i, lookup[want]]
        lookup[num] = i
    return []
