class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        res=0
        start=prices[0]
        for i in range(1,len(prices)):
            profit=prices[i]-start

            res=max(res,profit)

            if  start>prices[i]:
                start=prices[i]
        return res

