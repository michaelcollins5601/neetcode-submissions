# Longest Consecutive Sequence (Medium)
# https://neetcode.io/problems/longest-consecutive-sequence/question

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        table = set(nums)
        longest = 0

        while table:
            num = table.pop()  
            length = 1

            next_num = num + 1
            while next_num in table:
                table.remove(next_num)
                length += 1
                next_num += 1

            prev_num = num - 1
            while prev_num in table:
                table.remove(prev_num)
                length += 1
                prev_num -= 1

            longest = max(longest, length)

        return longest
