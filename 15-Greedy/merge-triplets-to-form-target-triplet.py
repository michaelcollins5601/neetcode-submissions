# Merge Triplets to Form Target Triplet (Medium)
# https://neetcode.io/problems/merge-triplets-to-form-target/question

class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        res = [0, 0, 0]
        for triplet in triplets:
            check = True
            for i, val in enumerate(triplet):
                if val > target[i]:
                    check = False
            if check:
                res = [max(res[i], triplet[i]) for i in range(3)]
        
        return res == target
