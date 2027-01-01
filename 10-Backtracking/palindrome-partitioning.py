# Palindrome Partitioning (Medium)
# https://neetcode.io/problems/palindrome-partitioning/question

class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res, cur = [], []

        def is_palindrome(left, right):
            while left < right:
                if s[left] != s[right]:
                    return False
                left += 1
                right -= 1
            return True

        def partition(start):
            if start == len(s):
                res.append(cur.copy())
                return

            for end in range(start, len(s)):
                if is_palindrome(start, end):
                    cur.append(s[start:end + 1])
                    partition(end + 1)
                    cur.pop()

        partition(0)
        return res
