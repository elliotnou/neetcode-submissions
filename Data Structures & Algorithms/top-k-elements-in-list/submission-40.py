class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        

        # frequency of a num can be [0, len(nums)]

        buckets = [[] for i in range(len(nums)+1)]

        freq = Counter(nums)
        for key, val in freq.items():
            buckets[val].append(key)

        ret = []
        
        for i in range(len(buckets)-1, -1, -1):
            for n in buckets[i]:
                ret.append(n)
                if len(ret) == k:
                    return ret
        
