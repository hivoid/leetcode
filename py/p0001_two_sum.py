def two_sum(nums: list[int], target: int) -> list[int]:
    lookup = {}
    for i, num in enumerate(nums):
        want = target - num
        if want in lookup:
            return [i, lookup[want]]
        lookup[num] = i
    return []
