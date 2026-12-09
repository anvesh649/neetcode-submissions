class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        memo={}

        def dfs(r,c):
            if min(r,c)<0 or r>=m or c>=n:
                return 0;
            
            if r==m-1 and c==n-1:
                return 1;

            index = str(r)+str(c)

            if index in memo:
                return memo[index]
            
            memo[index]= dfs(r,c+1)+dfs(r+1,c)

            return memo[index]
            
        return dfs(0,0)