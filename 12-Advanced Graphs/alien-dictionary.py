# Alien Dictionary (Hard)
# https://neetcode.io/problems/foreign-dictionary/question

class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        
        graph = {}
        for word in words:          
            for char in word:     
                graph[char] = set() 

        indegree = {}
        for char in graph:    
            indegree[char] = 0


        for i in range(len(words) - 1):
            first, second = words[i], words[i + 1]
            if len(first) > len(second) and first.startswith(second):
                return ""

            for a, b in zip(first, second):
                if a != b:
                    if b not in graph[a]:
                        graph[a].add(b)
                        indegree[b] += 1
                    break

        # Topological sort the character precedence constraints.
        queue = []
        for char in indegree:
            if indegree[char] == 0:
                queue.append(char)   
        order = []

        while queue:
            char = queue.pop()
            order.append(char)
            for neighbor in graph[char]:
                indegree[neighbor] -= 1
                if indegree[neighbor] == 0:
                    queue.append(neighbor)

        return "".join(order) if len(order) == len(graph) else ""

