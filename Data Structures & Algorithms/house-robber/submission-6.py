class Solution:
    def rob(self, nums: List[int]) -> int:
        res=0

        dp=[0]*len(nums)

        if(len(nums)==1):
            return nums[0]

        dp[0]=nums[0]
        dp[1]=nums[1]

        for i in range(2,len(nums)):
            dp[i]=nums[i]+dp[i-2]

        print(dp)
        
        return max(dp)

        