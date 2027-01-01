# Permutations (Medium)
# https://neetcode.io/problems/permutations/question

class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res, cur = [], []
        used = [False] * len(nums)

        def permute():
            if len(cur) == len(nums):
                res.append(cur.copy())
                return

            for i in range(len(nums)):
                if used[i]:
                    continue

                # include
                used[i] = True
                cur.append(nums[i])
                permute()

                # exclude    
                cur.pop()
                used[i] = False

        permute()
        return res

