# Gas Station (Medium)
# https://neetcode.io/problems/gas-station/question

class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        n = len(gas)
        for i in range(n):
            gas[i] -= cost[i]

        start, end = n - 1, 0
        total = gas[start]
        
        while start > end:
            if total >= 0:
                total += gas[end]
                end += 1
            else:
                start -= 1
                total += gas[start]

        return start if total >= 0 else -1

