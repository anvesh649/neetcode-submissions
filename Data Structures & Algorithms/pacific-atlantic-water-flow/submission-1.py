class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:

        ROW,COL = len(heights),len(heights[0])
        directions=[[1,0],[0,1],[-1,0],[0,-1]]


        def dfs(r,c,visited,prev):

            if min(r,c)<0 or r>=ROW or c>=COL or (r,c) in visited:
                return
            
            if heights[r][c]<prev:
                return

            visited.add((r,c))     

            for (dx,dy) in directions:
                dfs(r+dx,c+dy,visited,heights[r][c])
        
        pacific = set()
        atlantic = set()

        for r in range(ROW):
            dfs(r,0,pacific,heights[r][0])
            dfs(r,COL-1,atlantic,heights[r][COL-1])
        
        for c in range(COL):
            dfs(0,c,pacific,heights[0][c])
            dfs(ROW-1,c,atlantic,heights[ROW-1][c])

        res=[]
        
        for r in range(ROW):
            for c in range(COL):
                if (r, c) in pacific and (r, c) in atlantic:
                    res.append([r, c])
        return res

