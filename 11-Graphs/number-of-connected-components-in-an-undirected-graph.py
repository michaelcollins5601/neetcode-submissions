# Number of Connected Components in an Undirected Graph (Medium)
# https://neetcode.io/problems/count-connected-components/question

class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        graph = [[] for _ in range(n)]

        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)

        visited = [False] * n
        components = 0

        def dfs(u):
            visited[u] = True

            for v in graph[u]:
                if not visited[v]:
                    dfs(v)

        for u in range(n):
            if not visited[u]:
                dfs(u)
                components += 1

        return components
