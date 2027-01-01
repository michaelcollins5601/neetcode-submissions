# Score of a String (Easy)
# https://neetcode.io/problems/score-of-a-string/question

class Solution:
    def scoreOfString(self, s: str) -> int:
        res = 0

        for i in range(0, len(s) - 1, 1):
            res += abs(ord(s[i]) - ord(s[i + 1]))
        return res

