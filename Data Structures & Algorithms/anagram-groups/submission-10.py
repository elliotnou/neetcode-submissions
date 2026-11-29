class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # for each string, map a frequency thing

        ret = defaultdict(list)
        for s in strs:
            freq = [0] * 26
            for c in s:
                freq[ord(c) - ord('a')] += 1
            
            ret[tuple(freq)].append(s)
        
        return list(ret.values())
            

            