class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        board_count = Counter(ch for r in board for ch in r)
        for ch, need in Counter(word).items():
            if board_count[ch] < need:
                return False

        ROW,COL = len(board),len(board[0])
        def dfs(r,c,i):

            if min(r,c)<0 or r>=ROW or c>=COL or board[r][c]!=word[i] or board[r][c]=="#":
                return False;
            
            if i==len(word)-1:
                return True

            i+=1

            temp = board[r][c]
            board[r][c]="#"
            exist = dfs(r+1,c,i) or dfs(r,c+1,i) or dfs(r-1,c,i) or dfs(r,c-1,i)
            board[r][c]=temp
            return exist


        for r in range(ROW):
            for c in range(COL):
                if dfs(r,c,0):
                    return True
        return False