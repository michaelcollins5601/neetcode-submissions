# Concatenation of Array (Easy)
# https://neetcode.io/problems/concatenation-of-array/question

class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        for i in range(len(nums)):
            nums.append(nums[i])
        return nums
