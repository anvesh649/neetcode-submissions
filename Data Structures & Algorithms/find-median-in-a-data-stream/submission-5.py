import heapq

class MedianFinder:

    def __init__(self):
        self.first=[]
        self.second=[]
        
    def addNum(self, num: int) -> None:
        heapq.heappush(self.second,num)

        if len(self.second)-len(self.first) >1:
            minPop = heapq.heappop(self.second)
            heapq.heappush(self.first,-minPop)


    def findMedian(self) -> float:
        if len(self.first) == len(self.second):
            maxPop = -self.first[0]
            minPop = self.second[0]
            return (minPop+maxPop)/2
        if len(self.second) > len(self.first):
            return self.second[0]


# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()