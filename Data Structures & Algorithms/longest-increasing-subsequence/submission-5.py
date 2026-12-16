import bisect
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        res=[nums[0]]
        
        for i in range(1,len(nums)):
            if res[-1]<nums[i]:
                res.append(nums[i])
                continue
            idx = bisect.bisect_left(res,nums[i])
            res[idx]=nums[i]
        return len(res) 
