class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # we know that the speed must be between 1 to max(piles)
        # we want to find the MINIMUM of this such that it can be eaten within h hours

        # use binary search
        l, r = 1, max(piles)
        ret = r
        while l <= r:
            m = (l + r) // 2
            t = 0
            for p in piles:
                t += -(-p//m)
            if t <= h:
                ret = m
                r = m-1
            else:
                l = m+1
        
        return ret
                


