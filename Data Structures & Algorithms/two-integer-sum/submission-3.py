class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # store the diff
        diff = {}
        for i, n in enumerate(nums):
            probe = target - n
            if probe in diff:
                return [diff[probe], i]
            diff[n] = i
        