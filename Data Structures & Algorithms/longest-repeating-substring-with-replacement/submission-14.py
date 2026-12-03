class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq = [0]*26
        l = 0
        ret = 0
        for r in range(len(s)):
            # must maintain window so that LENGTH OF WINDOW - NUMBER OF OCCURRENCES of HIGHEST OCCURRING lettteris <= k. 
            freq[ord(s[r]) - ord('A')] += 1
            
            while r-l+1 - max(freq) > k:
                freq[ord(s[l]) - ord('A')] -= 1
                l += 1
            
            
            ret = max(ret, r-l+1)
            

        
        return ret
