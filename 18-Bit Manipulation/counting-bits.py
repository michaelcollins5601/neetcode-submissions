# Counting Bits (Easy)
# https://neetcode.io/problems/counting-bits/question

class Solution:
    def countBits(self, n: int) -> List[int]:
        res = (n + 1) * [0]
        for i in range(n + 1):
            for bit in range(32):
                if (i >> bit) & 1:
                    res[i] += 1
        
        return res

        
