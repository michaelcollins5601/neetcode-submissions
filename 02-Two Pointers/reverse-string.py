# Reverse String (Easy)
# https://neetcode.io/problems/reverse-string/question

class Solution:
    def reverseString(self, s: List[str]) -> None:
        n = len(s) - 1
        if n < 1:
            return
        i, j = 0, n
        while i < j:
            s[i], s[j] = s[j], s[i]
            i += 1
            j -= 1

        """
        Do not return anything, modify s in-place instead.
        """
        
