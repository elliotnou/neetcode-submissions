class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # find a cycle
        slow, fast = nums[0], nums[0]

        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break
        
        # slow is fast
        # distance to the beginning of the cycle is distance from front

        slow2 = fast
        slow = nums[0]
        while slow != slow2:
            slow2 = nums[slow2]
            slow = nums[slow]

        
        return slow