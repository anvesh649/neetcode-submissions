import bisect

class MedianFinder:

    def __init__(self):
        self.nums=[]
        

    def addNum(self, num: int) -> None:
        self.nums.insert(bisect.bisect(self.nums,num),num)

    def findMedian(self) -> float:
        if(len(self.nums) % 2 ==0):
            middle = int(len(self.nums)/2)
            return (self.nums[middle]+self.nums[middle-1])/2
        else:
            return self.nums[len(self.nums)//2]


# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()