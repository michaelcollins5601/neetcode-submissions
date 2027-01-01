# Combination Sum (Medium)
# https://neetcode.io/problems/combination-target-sum/question

class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res, cur = [], []

        def combinationSum(i, cur_sum):
            if target == cur_sum:
                res.append(cur.copy())
                return

            if i == len(nums) or cur_sum > target:
                return

            # include 
            cur.append(nums[i])
            combinationSum(i, cur_sum + nums[i])

            # exclude 
            cur.pop()
            combinationSum(i + 1, cur_sum)

        combinationSum(0, 0)
        return res
