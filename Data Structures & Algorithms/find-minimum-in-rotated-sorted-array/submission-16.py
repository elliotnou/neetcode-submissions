class Solution:
    def findMin(self, nums: List[int]) -> int:
        
        l, r = 0, len(nums) - 1
        ret = nums[0]
        while l <= r:
            m = (l + r) // 2
            if nums[m] <= nums[r]:
                ret = min(nums[m], ret)
                r = m-1
            else:
                l = m+1
        
        return ret