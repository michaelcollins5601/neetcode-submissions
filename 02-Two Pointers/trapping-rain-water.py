# Trapping Rain Water (Hard)
# https://neetcode.io/problems/trapping-rain-water/question

class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        res = 0
        curr1 = 0
        for i in range(n):
            if height[i] >= height[curr1]:
                for j in range (curr1 + 1, i, 1):
                    res += height[curr1] - height[j]
                
                curr1 = i

        curr2 = n - 1
        for i in range (n - 1, curr1 - 1, -1):
            if height[i] >= height[curr2]:
                for j in range (curr2 - 1, i, -1):
                    res += height[curr2] - height[j]
                
                curr2 = i
        return res

