# Graph Valid Tree (Medium)
# https://neetcode.io/problems/valid-tree/question

class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n - 1:
            return False

        adj = [[] for _ in range(n)]

        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)

        visited = set()

        def dfs(v):
            visited.add(v)

            for u in adj[v]:
                if u not in visited:
                    dfs(u)

        dfs(0)

        return len(visited) == n
