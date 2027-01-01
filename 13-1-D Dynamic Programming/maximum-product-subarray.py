# Maximum Product Subarray (Medium)
# https://neetcode.io/problems/maximum-product-subarray/question

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = nums[0]
        curMin = curMax = 1

        for num in nums:
            prevMax, prevMin = curMax, curMin

            curMax = max(num, num * prevMax, num * prevMin)
            curMin = min(num, num * prevMax, num * prevMin)

            res = max(res, curMax)

        return res
