# Best Time to Buy and Sell Stock with Cooldown (Medium)
# https://neetcode.io/problems/buy-and-sell-crypto-with-cooldown/question

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if not prices:
            return 0

        hold = -prices[0]       
        sold = float("-inf")    
        rest = 0             

        for p in prices[1:]:
            prev_hold, prev_sold, prev_rest = hold, sold, rest

            hold = max(prev_hold, prev_rest - p)
            sold = prev_hold + p
            rest = max(prev_rest, prev_sold)

        return max(sold, rest)
