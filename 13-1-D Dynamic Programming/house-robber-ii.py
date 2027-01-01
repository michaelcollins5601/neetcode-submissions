# House Robber II (Medium)
# https://neetcode.io/problems/house-robber-ii/question

class Solution:
    def rob(self, nums: List[int]) -> int:

        def rob(nums):
            rob1, rob2 = 0, 0

            for num in nums:
                rob1, rob2 = rob2, max(rob1 + num, rob2)

            return rob2

        if len(nums) == 1:
            return nums[0]

        return max(rob(nums[1:]), rob(nums[:-1]))

        
         
        
        
        
