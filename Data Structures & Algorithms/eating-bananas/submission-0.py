class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        l,r = 1,max(piles)

        while l<=r:
            k=(l+r)//2
            
            totalHours=0
            for p in piles:
                totalHours+=math.ceil(float(p)/k)
            
            if totalHours<=h:
                res=k
                r-=1
            else:
                l+=1
        return res


            