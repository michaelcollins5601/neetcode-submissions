# Surrounded Regions (Medium)
# https://neetcode.io/problems/surrounded-regions/question

class Solution:
    def solve(self, board: List[List[str]]) -> None:
        ROWS, COLS = len(board), len(board[0])
        q = deque()

        def mark(r, c):
            if 0 <= r < ROWS and 0 <= c < COLS and board[r][c] == "O":
                board[r][c] = "T"
                q.append((r, c))

        for r in range(ROWS):
            mark(r, 0)
            mark(r, COLS - 1)

        for c in range(COLS):
            mark(0, c)
            mark(ROWS - 1, c)

        while q:
            r, c = q.popleft()

            mark(r + 1, c)
            mark(r - 1, c)
            mark(r, c + 1)
            mark(r, c - 1)

        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == "O":
                    board[r][c] = "X"
                elif board[r][c] == "T":
                    board[r][c] = "O"

                    
