class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memo = {}

        def dfs(i, total):
            if total == 0:                    # made the exact amount
                return 0
            if i == len(coins) or total < 0:  # no coins left, or overshot
                return float('inf')
            if (i, total) in memo:
                return memo[(i, total)]

            # include coins[i]: use 1 coin, stay at i (can reuse it)
            include = 1 + dfs(i, total - coins[i])

            # skip coins[i]: move on to the next coin
            skip = dfs(i + 1, total)

            memo[(i, total)] = min(include, skip)
            return memo[(i, total)]

        res = dfs(0, amount)
        return res if res != float('inf') else -1