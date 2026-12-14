class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res=[]
        nums.sort()

        def backtracking(curr,i,target):
            if target==0:
                res.append(curr.copy())
                return
            if i>=len(nums) or target<0:
                return
            if target-nums[i]<0:
                return
            curr.append(nums[i])
            backtracking(curr,i,target-nums[i])
            curr.pop()
            backtracking(curr,i+1,target)
            

        backtracking([],0,target)

        return res