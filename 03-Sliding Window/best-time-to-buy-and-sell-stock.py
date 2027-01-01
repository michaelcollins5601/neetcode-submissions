# Best Time to Buy and Sell Stock (Easy)
# https://neetcode.io/problems/buy-and-sell-crypto/question

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy, sell = 0, 0
        res = 0
        while sell < len(prices):
            if prices[sell] < prices[buy]:
                buy = sell
            res = max(res, prices[sell] - prices[buy])
            sell += 1

        return res
