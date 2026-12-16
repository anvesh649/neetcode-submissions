class Solution:
    def climbStairs(self, n: int) -> int:
        if n<=2:
            return n

        dp1=1
        dp2=2

        for i in range(2,n):
            dp2,dp1=dp1+dp2,dp2
        
        return dp2
