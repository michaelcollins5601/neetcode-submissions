# Reverse Integer (Medium)
# https://neetcode.io/problems/reverse-integer/question

class Solution:
    def reverse(self, x: int) -> int:
        sign = -1 if x < 0 else 1
        x = abs(x)
        a = 0

        while x:
            digit = x % 10
            x //= 10

            if a > 214748364 or (a == 214748364 and digit > 7):
                return 0

            a = a * 10 + digit

        return a * sign
