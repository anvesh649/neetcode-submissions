class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        res=[]
        def backtrack(i,total,curr):

            if total== target:
                res.append(curr.copy())
                return
            
            if total >target or i>=len(nums):
                return;

            if total + nums[i] > target:
                return

            curr.append(nums[i])
            backtrack(i,total+nums[i],curr)
            curr.pop()
            backtrack(i+1,total,curr)            

        backtrack(0,0,[])

        return res