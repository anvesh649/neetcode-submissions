class Solution:
    def canJump(self, nums: List[int]) -> bool:
        memo={}
        def dfs(i):
            if i == len(nums)-1:
                return True

            if i>=len(nums):
                return False
            
            if(i in memo):
                return memo[i]
            
            for j in range(i+1,min(i+nums[i]+1,len(nums))):
                if(dfs(j)):
                    memo[i] = True
                    return memo[i]
            
            memo[i]=False
            return memo[i]
        
        return dfs(0)
            
