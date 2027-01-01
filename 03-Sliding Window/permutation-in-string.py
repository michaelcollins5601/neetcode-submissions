# Permutation in String (Medium)
# https://neetcode.io/problems/permutation-string/question

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n = len(s1)

        count = {} # s1 counter
        seen = {}

        for ch in s1:
            count[ch] = count.get(ch, 0) + 1

        for i, ch in enumerate(s2):
            seen[ch] = seen.get(ch, 0) + 1

            if i >= n:
                seen[s2[i - n]] -= 1

            check = True
            for key in count:
                if count[key] != seen.get(key, 0):
                    check = False
            if check:
                return True
            
        return False

                

                

        
