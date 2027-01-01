# Redundant Connection (Medium)
# https://neetcode.io/problems/redundant-connection/question

class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)
        graph = [[] for _ in range(n + 1)]

        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)

        def bfs(start, target, a, b):
            visited = [False] * (n + 1)
            queue = deque([start])
            visited[start] = True

            while queue:
                u = queue.popleft()

                if u == target:
                    return True

                for v in graph[u]:
                    if (u == a and v == b) or (u == b and v == a):
                        continue

                    if not visited[v]:
                        visited[v] = True
                        queue.append(v)

            return False

        for u, v in reversed(edges):
            if bfs(u, v, u, v):
                return [u, v]
