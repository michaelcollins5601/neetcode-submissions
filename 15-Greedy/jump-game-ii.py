# Jump Game II (Medium)
# https://neetcode.io/problems/jump-game-ii/question

class Solution:
    def jump(self, nums: List[int]) -> int:
        res = cur = 0
        max_jump, new_jump = nums[0], 0

        while cur < len(nums) - 1:

            if max_jump >= len(nums) - 1:
                return res + 1

            for j in range(cur, max_jump + 1):
                new_jump = max(j + nums[j], new_jump)
            cur = max_jump
            res += 1
            max_jump = new_jump

        return res
