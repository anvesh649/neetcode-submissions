import bisect
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        res=[nums[0]]
        
        for i in range(1,len(nums)):
            if res[-1]>=nums[i]:
                res[-1]=nums[i]
            else:
                res.insert(bisect.bisect_left(res,nums[i]),nums[i])
        return len(res) 
