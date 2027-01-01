# Happy Number (Easy)
# https://neetcode.io/problems/non-cyclical-number/question

class Solution:
    def isHappy(self, n: int) -> bool:

        def nextNum(n):
            cur = 0
            while n:
                cur += (n % 10) ** 2
                n //= 10
            return cur

        slow = n
        fast = nextNum(n)

        while slow != fast:
            slow = nextNum(slow)
            fast = nextNum(nextNum(fast))

        return slow == 1
