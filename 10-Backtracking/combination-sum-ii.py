# Combination Sum II (Medium)
# https://neetcode.io/problems/combination-target-sum-ii/question

class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res, cur = [], []
        candidates.sort()

        def next_value_idx(i):
            while i + 1 < len(candidates) and candidates[i + 1] == candidates[i]:
                i += 1
            return i + 1

        def combinationSum2(i, cur_sum):
            if target == cur_sum:
                res.append(cur.copy())
                return

            if i == len(candidates) or cur_sum > target:
                return

            # include
            cur.append(candidates[i])
            combinationSum2(i + 1, cur_sum + candidates[i])

            # exclude
            cur.pop()
            combinationSum2(next_value_idx(i), cur_sum)

        combinationSum2(0, 0)
        return res
