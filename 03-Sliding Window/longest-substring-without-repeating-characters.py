# Longest Substring Without Repeating Characters (Medium)
# https://neetcode.io/problems/longest-substring-without-duplicates/question

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = {}
        res = 0
        start, end = 0, 0

        for end, ch in enumerate(s):
            if ch in seen and seen[ch] >= start:
                start = seen[ch] + 1

            seen[ch] = end
            res = max(res, end - start + 1)

        return res


