# K Closest Points to Origin (Medium)
# https://neetcode.io/problems/k-closest-points-to-origin/question

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap, res = [], []

        for x, y in points:
            dist = x ** 2 + y ** 2
            heapq.heappush(heap, [-dist, x, y])
            if len(heap) > k:
                heapq.heappop(heap)

        for dist, x, y in heap:
            res.append([x, y])
        return res
