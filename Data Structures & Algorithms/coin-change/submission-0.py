class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        res=[]
        coins.sort()

        self.maxLen=-1

        def backtracking(curr,i,target):
            if target==0:
                if self.maxLen==-1:
                    self.maxLen = len(curr)
                else:
                    self.maxLen=min(self.maxLen,len(curr))
                return
            if i>=len(coins) or target<0:
                return
            if target-coins[i]<0:
                return
            curr.append(coins[i])
            backtracking(curr,i,target-coins[i])
            curr.pop()
            backtracking(curr,i+1,target)
            

        backtracking([],0,amount)

        return self.maxLen