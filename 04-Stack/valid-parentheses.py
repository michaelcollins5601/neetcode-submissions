# Valid Parentheses (Easy)
# https://neetcode.io/problems/validate-parentheses/question

class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        Parentheses = {']' : '[', '}' : '{', ')' : '('}
        for ch in s:
            if ch in Parentheses:
                if not stack or Parentheses[ch] != stack[-1]:
                    return False
                else:
                    stack.pop()
            else:
                stack.append(ch)

        return not stack
