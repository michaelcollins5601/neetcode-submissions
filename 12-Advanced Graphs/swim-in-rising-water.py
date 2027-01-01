# Swim in Rising Water (Hard)
# https://neetcode.io/problems/swim-in-rising-water/question

class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        n = len(grid)

        dist = [[float('inf')] * n for _ in range(n)]
        dist[0][0] = grid[0][0]

        pq = [(grid[0][0], 0, 0)]
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        while pq:
            d, i, j = heapq.heappop(pq)

            if d > dist[i][j]:
                continue

            if i == n - 1 and j == n - 1:
                return d

            for di, dj in directions:
                ni, nj = i + di, j + dj

                if 0 <= ni < n and 0 <= nj < n:
                    new_dist = max(d, grid[ni][nj])

                    if new_dist < dist[ni][nj]:
                        dist[ni][nj] = new_dist
                        heapq.heappush(pq, (new_dist, ni, nj))

                        
