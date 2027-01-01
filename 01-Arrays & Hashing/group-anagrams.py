# Group Anagrams (Medium)
# https://neetcode.io/problems/anagram-groups/question

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anag = {}
        for i in strs:
            count = [0] * 26
            for c in i:
                count[ord(c) - ord('a')] += 1
            sorted_chars = tuple(count)
            if sorted_chars not in anag:
                anag[sorted_chars] = []
            anag[sorted_chars].append(i)
        return list(anag.values())



        
