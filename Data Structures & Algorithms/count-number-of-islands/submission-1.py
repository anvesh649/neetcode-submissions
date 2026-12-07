class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        row,col = len(grid),len(grid[0])
        directions=[[1,0],[-1,0],[0,1],[0,-1]]

        length=0

        def dfs(i,j):
            if min(i,j)<0 or i>=row or j>=col or grid[i][j]=="0":
                return

            grid[i][j]="0"            
            for (dir_x,dir_y) in directions:
                dfs(i+dir_x,j+dir_y)
        
        for i in range(row):
            for j in range(col):
                if grid[i][j]=="1":
                    dfs(i,j)
                    length+=1
        return length