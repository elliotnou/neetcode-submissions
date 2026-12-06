class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # sliding window approach
        # we maintain a set?

        window = set()
        l = 0
        ret = 0
        for r in range(len(s)):
            while s[r] in window:
                window.remove(s[l])
                l += 1
            
            window.add(s[r])
            
            ret = max(ret, r-l+1)
        
        return ret

