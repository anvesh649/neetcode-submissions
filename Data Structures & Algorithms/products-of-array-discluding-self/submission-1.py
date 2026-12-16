class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix=[]
        suffix=[]
        pre=1

        for num in nums:
            prefix.append(pre)
            pre = pre*num

        suff=1
        
        for i in range(len(nums)-1,-1,-1):
            suffix.append(suff)
            suff=suff*nums[i]
        suffix=suffix[::-1]

        res=[]

        for i in range(len(nums)):
            res.append(prefix[i]*suffix[i])

        return res