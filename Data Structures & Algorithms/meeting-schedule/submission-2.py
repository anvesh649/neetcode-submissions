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
            if heap and heap[0]<=interval.start:
                heapq.heappop(heap)
            heapq.heappush(heap,interval.end)
        print(heap)
        return len(heap)==1