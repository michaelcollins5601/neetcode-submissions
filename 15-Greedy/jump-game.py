# Jump Game (Medium)
# https://neetcode.io/problems/jump-game/question

class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n, max_len = len(nums), nums[0]
        for i in range(n):
            if max_len < 0:
                return False
            if nums[i] >= max_len:
                max_len = nums[i]
            max_len -= 1

        return True
