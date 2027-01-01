# Edit Distance (Medium)
# https://neetcode.io/problems/edit-distance/question


class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        if len(word1) < len(word2):
            word1, word2 = word2, word1

        dp = list(range(len(word2) + 1))

        for i in range(1, len(word1) + 1):
            prev = dp[0]
            dp[0] = i

            for j in range(1, len(word2) + 1):
                temp = dp[j]

                if word1[i - 1] == word2[j - 1]:
                    dp[j] = prev
                else:
                    dp[j] = 1 + min(
                        dp[j],       # Delete
                        dp[j - 1],   # Insert
                        prev         # Replace
                    )

                prev = temp

        return dp[-1]
