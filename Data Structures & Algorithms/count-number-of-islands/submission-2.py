class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        directions=[[1,0],[0,1],[-1,0],[0,-1]]
        islands=0

        ROW,COL = len(grid),len(grid[0])

        def search(r,c):
            if r>=ROW or c>=COL or min(r,c)<0 or grid[r][c]=="0":
                return
            
            grid[r][c]="0"
            
            for (dir_x,dir_y) in directions:
                search(r+dir_x,c+dir_y)

        for r in range(ROW):
            for c in range(COL):
                if grid[r][c]=="1":
                    search(r,c)
                    islands+=1
        return islands