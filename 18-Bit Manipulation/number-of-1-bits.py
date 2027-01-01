# Number of 1 Bits (Easy)
# https://neetcode.io/problems/number-of-one-bits/question

class Solution:
    def hammingWeight(self, n: int) -> int:
        res = 0
        for i in range(32):
            if (n >> i) & 1:
                res += 1
        
        return res
