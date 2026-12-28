class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key = lambda x:x[0])

        res = []

        for i in range(len(intervals)):
            if i == 0:
                res.append(intervals[i])
            else:
                if res[-1][1]<intervals[i][0]:
                    res.append(intervals[i])
                else:
                    popped = res.pop()
                    res.append([min(intervals[i][0], popped[0]), max(intervals[i][1], popped[1])])
        return res
                