class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l,r=0,len(heights)-1

        maxArea=float('-inf')

        while l<=r:

            calculatedArea= (r-l) * min(heights[l],heights[r])
            maxArea=max(calculatedArea,maxArea)

            if heights[l]<=heights[r]:
                l+=1
            else:
                r-=1
        return maxArea
            

