class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        res = []
        for i in range(len(intervals)):
            if newInterval[1]<intervals[i][0]:
                res.append(newInterval) #if the next interval is non overlapping then all the forthcoming ones will be non overlapping as well
                res.extend(intervals[i:])
                return res
            
            elif newInterval[0]>intervals[i][1]:
                res.append(intervals[i]) #but newinterval coudl still overlap with next forthcoming intervcals
            else:
                newInterval = [min(newInterval[0], intervals[i][0]),max(newInterval[1],intervals[i][1])]
                #dont add yet as this new interval could still overlap with forthcoming ones
        res.append(newInterval)

        return res
            
