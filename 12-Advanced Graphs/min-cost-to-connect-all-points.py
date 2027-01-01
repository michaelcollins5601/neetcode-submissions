# Min Cost to Connect All Points (Medium)
# https://neetcode.io/problems/min-cost-to-connect-points/question

class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        visited = [False] * n
        dist = [float('inf')] * n
        dist[0] = 0

        res = 0

        for _ in range(n):
            u = -1

            for i in range(n):
                if not visited[i] and (u == -1 or dist[i] < dist[u]):
                    u = i

            visited[u] = True
            res += dist[u]

            for v in range(n):
                if not visited[v]:
                    d = abs(points[u][0] - points[v][0]) + \
                        abs(points[u][1] - points[v][1])

                    dist[v] = min(dist[v], d)

        return res
