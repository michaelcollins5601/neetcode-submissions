# Rotting Oranges (Medium)
# https://neetcode.io/problems/rotting-fruit/question

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        res = count = 0
        m, n = len(grid), len(grid[0])
        q = deque()

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2:
                    q.append((i, j))
                elif grid[i][j] == 1:
                    count += 1

        directions = [(1,0), (-1,0), (0,1), (0,-1)]

        while q and count:
            for _ in range(len(q)):
                i, j = q.popleft()

                for dir_i, dir_j in directions:
                    cur_i, cur_j = i + dir_i, j + dir_j

                    if cur_i < 0 or cur_j < 0 or cur_i == m or cur_j == n:
                        continue

                    if grid[cur_i][cur_j] == 1:
                        grid[cur_i][cur_j] = 2
                        count -= 1
                        q.append((cur_i, cur_j))
            res += 1

        return res if count == 0 else -1

