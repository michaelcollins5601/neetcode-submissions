# Largest Rectangle in Histogram (Hard)
# https://neetcode.io/problems/largest-rectangle-in-histogram/question

class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        res = 0
        for i, height in enumerate(heights):
            idx = i
            while stack and stack[-1][0] > height:
                cur_height, idx = stack.pop()
                cur_sum = (i - idx) * cur_height
                res = max(res, cur_sum)
                
            stack.append([height, idx])

        while stack:
            cur_height, idx = stack.pop()
            cur_sum = (len(heights) - idx) * cur_height
            res = max(res, cur_sum)

        return res

