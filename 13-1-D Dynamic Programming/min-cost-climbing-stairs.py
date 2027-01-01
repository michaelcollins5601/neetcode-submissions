# Min Cost Climbing Stairs (Easy)
# https://neetcode.io/problems/min-cost-climbing-stairs/question

class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:

        prev_2, prev = cost[0], cost[1]
        
        for i in range(2, len(cost)):
            temp = prev
            prev = cost[i] + min(prev, prev_2)
            prev_2 = temp
        
        return min(prev, prev_2)
        
