# Top K Frequent Elements (Medium)
# https://neetcode.io/problems/top-k-elements-in-list/question

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for x in nums:
            if x in freq:
                freq[x] += 1
            else:
                freq[x] = 1

        items = list(freq.items())
        items.sort(key=self.count_value)

        result = []
        for i in range(len(items) - k, len(items)):
            result.append(items[i][0])
        return result

    def count_value(self, item):
        number, count = item
        return count
