# Multiply Strings (Medium)
# https://neetcode.io/problems/multiply-strings/question

class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        num1, num2 = num1[::-1], num2[::-1]
        res = [0] * (len(num1) + len(num2))

        for i, a in enumerate(num1):
            for j, b in enumerate(num2):
                res[i + j] += int(a) * int(b)

        for i in range(len(res) - 1):
            res[i + 1] += res[i] // 10
            res[i] %= 10

        return ''.join(map(str, res[::-1])).lstrip('0') or '0'
