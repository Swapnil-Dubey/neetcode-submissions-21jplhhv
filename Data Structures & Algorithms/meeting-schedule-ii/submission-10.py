"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        # maintain count (at a point in time whats the current number of meetings happening at this time)
        #to calc count, we look at start times and also end times of each meeting
        
        intervals.sort(key = lambda x:x.start)

        count = 0
        res = 0

        #maintain. a min heap of endtimes

        endtime = []
        
        for i in range(len(intervals)):
            if i ==0:
                heapq.heappush(endtime, intervals[i].end)
            else:
                while len(endtime)>0 and intervals[i].start>=endtime[0]: #####
                    heapq.heappop(endtime)
                heapq.heappush(endtime, intervals[i].end)

            count = len(endtime)
            res = max(res,count)


        return res
    