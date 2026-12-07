class Solution:
    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:
        directions=[[1,0],[0,-1],[0,1],[-1,0]]
        row,col = len(heights),len(heights[0])

        pacific = atlantic = False

        res=[]

        def dfs(r,c,prevVal):
            nonlocal pacific, atlantic
            
            if c<0 or r<0:
                pacific = True
                return
            if r>=row or c>=col:
                atlantic = True
                return
            if heights[r][c]>prevVal:
                return;

            
            temp = heights[r][c]
            heights[r][c] = float('inf')

            for (dir_x,dir_y) in directions:
                dfs(r+dir_x,c+dir_y,temp)
                if pacific and atlantic:
                    break
            heights[r][c]=temp
        
        for r in range(row):
            for c in range(col):
                pacific = False
                atlantic = False
                dfs(r,c,float('inf'))
                if pacific and atlantic:
                    res.append([r,c])
        return res

