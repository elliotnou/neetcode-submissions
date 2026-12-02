class TimeMap:

    def __init__(self):
        self.timemap = defaultdict(list) # val = [value, timestamp]
        


    def set(self, key: str, value: str, timestamp: int) -> None:
        self.timemap[key].append([value, timestamp])
        
    def get(self, key: str, timestamp: int) -> str:
        # from a LIST of values, binary search for the max timestamp that is <= timestamp
        vals = self.timemap[key]
        l, r = 0, len(vals) - 1
        ret = ""
        while l <= r:
            m = (l + r) // 2
            if vals[m][1] <= timestamp:
                ret = vals[m][0]
                # include m, but search for a bigger
                l = m + 1
            else:
                r = m - 1
        
        return ret

        
