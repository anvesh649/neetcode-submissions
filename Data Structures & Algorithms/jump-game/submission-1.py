class Solution:
    def canJump(self, nums: List[int]) -> bool:
        def dfs(i):
            if i == len(nums)-1:
                return True

            if i>=len(nums):
                return False
            
            for j in range(i+1,min(i+nums[i]+1,len(nums))):
                if(dfs(j)):
                    return True
            
            return False
        
        return dfs(0)
            
