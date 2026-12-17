class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        
        maxCurr,minCurr=1,1

        res=nums[0]

        for num in nums:
            temp = num*maxCurr
            maxCurr = max(temp,num,num*minCurr)
            minCurr=min(temp,num,num*minCurr)
            res=max(res,maxCurr)

        return res