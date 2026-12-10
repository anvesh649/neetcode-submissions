class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        unique = set(nums)

        res=1

        for num in nums:

            if (num-1) not in unique:
                length=1
                while (num+length) in unique:
                    length+=1
                res=max(length,res)
        
        return res



