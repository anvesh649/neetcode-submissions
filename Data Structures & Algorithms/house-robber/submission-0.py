class Solution:
    def rob(self, nums: List[int]) -> int:
        dp=[0]*(len(nums))

        for i in range(len(nums)):
            prev=0
            prevIndex = i-2
            if prevIndex>=0:
                prev = dp[i-2]

            dp[i] = nums[i]+prev
        
        return max(dp)