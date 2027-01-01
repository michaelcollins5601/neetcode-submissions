# Encode and Decode Strings (Medium)
# https://neetcode.io/problems/string-encode-and-decode/question

class Solution:
    def encode(self, strs: List[str]) -> str:
        combined = ''
        for s in strs:
            combined += str(len(s)) + '#' + s
        return combined

    def decode(self, s: str) -> List[str]:
        result, start, end = [], 0, 0

        while end < len(s): 
            start = s.find('#', start) + 1
            end = start + int(s[end : start - 1])

            result.append(s[start : end])
            start = end

        return result
