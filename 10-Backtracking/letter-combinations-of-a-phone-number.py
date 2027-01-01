# Letter Combinations of a Phone Number (Medium)
# https://neetcode.io/problems/combinations-of-a-phone-number/question

class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []

        res, cur = [], []

        def dfs(i):
            if i == len(digits):
                res.append("".join(cur))
                return
            
            digit = int(digits[i])
            letters_count = 4 if digit in (7, 9) else 3
            offset = (digit - 2) * 3

            if digit > 7:
                offset += 1                                

            for j in range(letters_count):
                cur.append(chr(ord("a") + offset + j))
                dfs(i + 1)
                cur.pop()

        dfs(0)
        return res
                
            
            
            
        
        
