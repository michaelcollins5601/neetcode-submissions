# Shortest Palindrome (Hard)
# https://neetcode.io/problems/shortest-palindrome/question

class Solution:
    def shortestPalindrome(self, s: str) -> str:
        rev = s[::-1]
        combined = s + "#" + rev
        lps = [0] * len(combined)

        j = 0

        for i in range(1, len(combined)):
            while j > 0 and combined[i] != combined[j]:
                j = lps[j - 1]

            if combined[i] == combined[j]:
                j += 1

            lps[i] = j

        return rev[:len(s) - lps[-1]] + s
