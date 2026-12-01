class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        lib = {}
        for i, k in enumerate(nums):
            want = target - k
            if want in lib:
                return [i, lib[want]]
            lib[k] = i
        return []
