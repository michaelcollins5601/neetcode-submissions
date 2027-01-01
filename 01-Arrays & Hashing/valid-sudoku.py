# Valid Sudoku (Medium)
# https://neetcode.io/problems/valid-sudoku/question

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [0] * 9
        for r in range(9):
            for c in range(9):
                ch = board[r][c]
                if ch != '.':
                    idx = ord(ch) - ord('1') 
                    if rows[idx] == 1:
                        return False
                    rows[idx] = 1
            rows = [0] * 9 

        cols = [0] * 9
        for c in range(9):
            for r in range(9):
                ch = board[r][c]
                if ch != '.':
                    idx = ord(ch) - ord('1')
                    if cols[idx] == 1:
                        return False
                    cols[idx] = 1
            cols = [0] * 9 

        for r0 in range(0, 9, 3):
            for c0 in range(0, 9, 3):
                squares = [0] * 9
                for r in range(r0, r0 + 3):
                    for c in range(c0, c0 + 3):
                        ch = board[r][c]
                        if ch != '.':
                            idx = ord(ch) - ord('1')
                            if squares[idx] == 1:
                                return False
                            squares[idx] = 1
        return True

        
