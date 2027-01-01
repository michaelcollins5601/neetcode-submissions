# Word Search (Medium)
# https://neetcode.io/problems/search-for-word/question

class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        def checkWord(i, j, cur):
            if cur == len(word):
                return True

            if (i == len(board) or j == len(board[0]) or i < 0 or j < 0
                or board[i][j] != word[cur]):
                return False
            
            board[i][j] = ""

            res = (checkWord(i + 1, j, cur + 1) or checkWord(i - 1, j, cur + 1) or 
                  checkWord(i, j + 1, cur + 1) or checkWord(i, j - 1, cur + 1))

            board[i][j] = word[cur]

            return res


        for r in range(len(board)):
            for c in range(len(board[0])):
                if checkWord(r, c, 0):
                    return True
        
        return False

        
