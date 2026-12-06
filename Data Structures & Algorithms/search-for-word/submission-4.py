class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:

        exist = [False]

        row, col = len(board), len(board[0])
        path = set()

        def dfs(i, j, curr):

            if i >= row or j >= col or i<0 or j<0 or (i, j) in path:
                return

            curr += board[i][j]


            if exist[0]:
                return

            if len(curr) > len(word):
                return
            if curr[-1] != word[len(curr)-1]:
                return
            if len(curr) == len(word) and curr == word:
                exist[0] = True
                return

            path.add((i, j))

            dfs(i + 1, j, curr)
            dfs(i - 1, j, curr)
            dfs(i, j + 1, curr)
            dfs(i, j-1, curr)

            path.remove((i,j))

        for i in range(row):
            for j in range(col):
                dfs(i, j, "")

        return exist[0]
