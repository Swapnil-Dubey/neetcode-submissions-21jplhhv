"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort(key = lambda x:x.start)

        recent = []

        for i in range(len(intervals)):
            if i == 0:
                recent = intervals[i]
            else:
                if recent.end>intervals[i].start:
                    return False
                else:
                    recent = intervals[i]
        return True
