# Find the Duplicate Number (Medium)
# https://neetcode.io/problems/find-duplicate-integer/question

class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        slow = fast = duplicate = 0
        while True:
            slow, fast = nums[slow], nums[nums[fast]]

            if slow == fast:
                break

        while duplicate != slow:
            duplicate, slow = nums[duplicate], nums[slow]
        
        return duplicate
