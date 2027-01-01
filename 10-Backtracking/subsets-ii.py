# Subsets II (Medium)
# https://neetcode.io/problems/subsets-ii/question

class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res, cur = [], []
        nums.sort()

        def next_value_idx(i):
            while i + 1 < len(nums) and nums[i + 1] == nums[i]:
                i += 1
            return i + 1

        def subset(i):
            if i == len(nums):
                res.append(cur.copy())
                return

            # include
            cur.append(nums[i])
            subset(i + 1)

            # exclude
            cur.pop()
            subset(next_value_idx(i))

        subset(0)

        return res
