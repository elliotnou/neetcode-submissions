class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # bucketsort
        # the frequency of a number can be anywher from 0, len(nums)

        # bucket size must be len(nums) + 1
        buckets = [[] for i in range(len(nums) + 1)] # creates len(nums) + 1 indepednent buckets

        freq = Counter(nums) 

        for key, value in freq.items():
            buckets[value].append(key)
        

        ret = []
        for i in range(len(buckets)-1, -1, -1):
            for n in buckets[i]:
                ret.append(n)
                if len(ret) == k:
                    return ret
