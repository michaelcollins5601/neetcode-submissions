# Generate Parentheses (Medium)
# https://neetcode.io/problems/generate-parentheses/question

class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res, cur = [], []

        def generateParenthesis(open_count, close_count):
            # append current path
            if len(cur) == 2 * n:
                res.append("".join(cur))
                return

            # include "("    
            if open_count < n:
                cur.append("(")
                generateParenthesis(open_count + 1, close_count)
                cur.pop()
                        
            # include ")" 
            if close_count < open_count:
                cur.append(")")
                generateParenthesis(open_count, close_count + 1)
                cur.pop()

        generateParenthesis(0, 0)
        return res
