# Sliding Window Maximum (Hard)
# https://neetcode.io/problems/sliding-window-maximum/question

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        res = []
        cur_max = deque()
        for i, num in enumerate(nums):
            while cur_max and cur_max[0] <= i - k:
                cur_max.popleft()

            while cur_max and num >= nums[cur_max[-1]]:
                cur_max.pop()

            cur_max.append(i)

            if i >= k - 1:
                res.append(nums[cur_max[0]])
        return res
