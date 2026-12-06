class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        row, col = len(board), len(board[0])

        def dfs(i, j, index, word):

            if index == len(word):
                return True

            if i >= row or j >= col or min(i, j) < 0 or board[i][j] != word[index]:
                return False

            board[i][j] = "#"

            res = (
                dfs(i + 1, j, index + 1, word)
                or dfs(i - 1, j, index + 1, word)
                or dfs(i, j + 1, index + 1, word)
                or dfs(i, j - 1, index + 1, word)
            )

            board[i][j] = word[index]

            return res
        res=[]

        for word in words:
            flag = False
            for i in range(row):
                if flag:
                    break;
                for j in range(col):
                    if dfs(i, j, 0,word):
                        res.append(word)
                        flag = True
                        break;

        return res
