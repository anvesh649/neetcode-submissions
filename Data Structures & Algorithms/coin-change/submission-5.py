class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        
        memo={}
        def dfs(total):
            if total == 0:
                return 0

            if total in memo:
                return memo[total]

            minCoins = 1e9

            for coin in coins:
                if total-coin >=0:
                    minCoins=min(1+dfs(total-coin),minCoins)
            
            memo[total]=minCoins
            
            return memo[total]
        
        minCoins = dfs(amount)
        return minCoins if minCoins<1e9 else -1 