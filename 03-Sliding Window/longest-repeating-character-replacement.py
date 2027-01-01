# Longest Repeating Character Replacement (Medium)
# https://neetcode.io/problems/longest-repeating-substring-with-replacement/question

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        res = 0
        start = 0
        max_freq = 0
        for end, ch in enumerate(s):
            count[ch] = count.get(ch, 0) + 1

            max_freq = max(max_freq, count[ch])
            window_len = end - start + 1

            while window_len - max_freq > k:
                count[s[start]] -= 1
                start += 1
                window_len -= 1

            res = max(res, window_len)

        

        return res
