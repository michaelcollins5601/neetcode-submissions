# House Robber (Medium)
# https://neetcode.io/problems/house-robber/question

class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n < 2:
            return nums[0]

        two, one = nums[0], max(nums[1], nums[0])
        
        for i in range(2, n):
            one, two = max(one, two + nums[i]), one
        
        return one
        
