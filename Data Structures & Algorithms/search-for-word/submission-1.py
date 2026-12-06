class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:

        exist = [False]

        row, col = len(board), len(board[0])

        def dfs(i, j, curr):

            if i >= row or j >= col or i<0 or j<0:
                return

            curr += board[i][j]

            if exist[0]:
                return

            if len(curr) > len(word):
                return
            if len(curr) == len(word) and curr == word:
                exist[0] = True
                return

            dfs(i + 1, j, curr)
            dfs(i - 1, j, curr)
            dfs(i, j + 1, curr)
            dfs(i, j-1, curr)

        for i in range(row):
            for j in range(col):
                dfs(i, j, "")

        return exist[0]
