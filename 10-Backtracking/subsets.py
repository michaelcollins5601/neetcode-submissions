# Subsets (Medium)
# https://neetcode.io/problems/subsets/question

class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        curr_path = []

        def subsets(i):
            if i >= len(nums):
                res.append(curr_path.copy())
                return

            curr_path.append(nums[i])

            subsets(i + 1)
            curr_path.pop()
            subsets(i + 1)

        subsets(0)

        return res




        
