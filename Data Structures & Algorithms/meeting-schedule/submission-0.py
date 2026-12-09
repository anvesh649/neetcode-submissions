"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

import heapq

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort(key= lambda x:x.start)
        heap = []

        for interval in intervals:
            if heap and interval.start<heap[0]:
                return False
                # heapq.heappop(heap,interval.start)
            heapq.heappush(heap,interval.end)
        return True