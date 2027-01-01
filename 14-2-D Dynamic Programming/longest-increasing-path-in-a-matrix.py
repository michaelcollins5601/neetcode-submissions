# Longest Increasing Path in a Matrix (Hard)
# https://neetcode.io/problems/longest-increasing-path-in-matrix/question

class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        m, n = len(matrix), len(matrix[0])
        dp = [[0] * n for _ in range(m)]

        def dfs(i, j):
            if dp[i][j] != 0:
                return dp[i][j]

            res = 0

            for di, dj in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                x, y = i + di, j + dj

                if (0 <= x < m and 0 <= y < n
                        and matrix[x][y] > matrix[i][j]):
                    res = max(res, dfs(x, y))

            dp[i][j] = 1 + res
            return dp[i][j]

        ans = 0

        for i in range(m):
            for j in range(n):
                ans = max(ans, dfs(i, j))

        return ans
