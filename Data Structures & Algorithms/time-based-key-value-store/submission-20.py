import math

class TimeMap:

    def __init__(self): #{key : [(timestamp, value)....]} binary search for timestamp so O(logn) complexity for searching value and O(1) insertion
        self.timemap = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.timemap:
            self.timemap[key].append((timestamp, value))
        else:
            self.timemap[key] = [(timestamp, value)]


    def get(self, key: str, timestamp: int) -> str:
        l = 0

        if key not in self.timemap:###################################################
            return ""

        r = len(self.timemap[key])-1
        res = math.inf
        #searching for max time stamp right below timestamp
        while l<=r:
            mid = (l+r)//2
            if self.timemap[key][mid][0]==timestamp:
                return self.timemap[key][mid][1]
            elif self.timemap[key][mid][0]>timestamp:
                r = mid-1
            else:
                res = self.timemap[key][mid][1]
                l = mid+1####################################################
        if res == math.inf:###################################################
            return ""
        else:
            return res
        
