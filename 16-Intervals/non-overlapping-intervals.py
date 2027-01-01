# Non Overlapping Intervals (Medium)
# https://neetcode.io/problems/non-overlapping-intervals/question

class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x: x[1])
        end = float('-inf')
        count = 0

        for start, finish in intervals:
            if start < end:
                count += 1
            else:
                end = finish

        return count
