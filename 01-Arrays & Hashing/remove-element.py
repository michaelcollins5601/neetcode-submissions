# Remove Element (Easy)
# https://neetcode.io/problems/remove-element/question

class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        k = 0
        for num in nums:
            if num != val:
                nums[k] = num
                k += 1
        return k
