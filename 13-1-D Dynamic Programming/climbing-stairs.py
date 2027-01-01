# Climbing Stairs (Easy)
# https://neetcode.io/problems/climbing-stairs/question

class Solution:
    def climbStairs(self, n: int) -> int:
        prev, two_prev = 1, 1

        for i in range(n - 1):
            prev, two_prev = prev + two_prev, prev

        return prev
