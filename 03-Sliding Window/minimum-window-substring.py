# Minimum Window Substring (Hard)
# https://neetcode.io/problems/minimum-window-with-characters/question

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        count = {} # t counter
        seen = {} # current window in s counter
        for ch in t:
            count[ch] = count.get(ch, 0) + 1

        total_to_match = len(count) # num of all the different letters in t
        cur_match = 0 # num of the different letters in t that matched in the window

        best_start, best_end = 0, float("inf") / 2 # best valid window
        
        start = 0
        for end, ch in enumerate(s):
            if ch in count:
                seen[ch] = seen.get(ch, 0) + 1
                if seen[ch] == count[ch]: # we matched a letter of t in the window
                    cur_match += 1

            while cur_match == total_to_match: # we matched all the letters of t
                cur_len, best_len = ((end + 1) - start), (best_end - best_start)
                if cur_len < best_len: # current (valid) window is smaller
                    best_start, best_end = start, end + 1 # update the shortest substring
                idx = s[start]

                if idx in count:
                    if seen[idx] == count[idx]:
                        cur_match -= 1 # we skipped a letter of t
                    seen[idx] -= 1

                start += 1 # window is valid -> subtract from left

        return "" if best_end > len(s) else s[best_start : best_end]


    
