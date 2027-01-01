# Reconstruct Itinerary (Hard)
# https://neetcode.io/problems/reconstruct-flight-path/question

class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:

        graph = {}

        for u, v in tickets:
            if u not in graph:
                graph[u] = []
            graph[u].append(v)

        for u in graph:
            graph[u].sort(reverse=True)

        path = []

        def dfs(u):
            while u in graph and graph[u]:
                v = graph[u].pop()
                dfs(v)

            path.append(u)

        dfs("JFK")

        return path[::-1]

        
