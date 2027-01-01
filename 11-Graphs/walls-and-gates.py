# Walls and Gates (Medium)
# https://neetcode.io/problems/islands-and-treasure/question

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        INF = 2147483647
        m, n = len(grid), len(grid[0])
        q = deque()

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0:
                    q.append((i, j))

        directions = [(1,0), (-1,0), (0,1), (0,-1)]

        while q:
            i, j = q.popleft()

            for dir_i, dir_j in directions:
                cur_i, cur_j = i + dir_i, j + dir_j

                if (cur_i < 0 or cur_j < 0 or cur_i == m or cur_j == n or
                grid[cur_i][cur_j] != INF):
                    continue

                grid[cur_i][cur_j] = grid[i][j] + 1
                q.append((cur_i, cur_j))
            
