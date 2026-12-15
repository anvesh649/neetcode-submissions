class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROW,COL = len(board),len(board[0])
        visited = set()
        def dfs(r,c,i):

            if min(r,c)<0 or r>=ROW or c>=COL or (r,c) in visited or board[r][c]!=word[i]:
                return False;
            
            if i==len(word)-1:
                return True

            i+=1

            visited.add((r,c))
            isExist = dfs(r+1,c,i) or dfs(r,c+1,i) or dfs(r-1,c,i) or dfs(r,c-1,i)
            visited.remove((r,c))
            return isExist


        for r in range(ROW):
            for c in range(COL):
                if dfs(r,c,0):
                    return True
        return False