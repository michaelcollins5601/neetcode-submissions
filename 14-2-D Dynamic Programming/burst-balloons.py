# Burst Balloons (Hard)
# https://neetcode.io/problems/burst-balloons/question

class Solution:
    def maxCoins(self, nums):
        n = len(nums)
        new_nums = [1] + nums + [1]

        dp = {}

        def dfs(l, r):
            if l > r:
                return 0

            if (l, r) in dp:
                return dp[(l, r)]

            best = 0

            for i in range(l, r + 1):
                coins = new_nums[l - 1] * new_nums[i] * new_nums[r + 1]
                coins += dfs(l, i - 1) + dfs(i + 1, r)

                best = max(best, coins)

            dp[(l, r)] = best
            return best

        return dfs(1, n)

        
