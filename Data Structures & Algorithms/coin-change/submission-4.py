class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        
        def dfs(total):
            if total == 0:
                return 0

            minCoins = 1e9

            for coin in coins:
                if total-coin >=0:
                    minCoins=min(1+dfs(total-coin),minCoins)
            
            return minCoins
        
        minCoins = dfs(amount)
        return minCoins if minCoins<1e9 else -1 