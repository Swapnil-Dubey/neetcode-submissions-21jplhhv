class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        #greedy approach, if overlap detected, delete the interval with the later end value

        res = []
        count =0 

        intervals.sort(key = lambda x:x[0])


        for i in range(len(intervals)):
            if i == 0:
                res.append(intervals[i])
            else:
                if intervals[i][0]<res[-1][1]:
                    count+=1
                    popped = res.pop()
                    if popped[1]<intervals[i][1]:
                        res.append(popped)
                    else:
                        res.append(intervals[i])
                else:
                    res.append(intervals[i])
        return count
