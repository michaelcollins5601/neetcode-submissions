# Last Stone Weight (Easy)
# https://neetcode.io/problems/last-stone-weight/question

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        for i in range(len(stones)):
            stones[i] *= -1
        heapq.heapify(stones)
        while len(stones) > 1:
            a, b = heapq.heappop(stones), heapq.heappop(stones)
            if a < b:
                heapq.heappush(stones, a - b)
        
        return -stones[0] if stones else 0
