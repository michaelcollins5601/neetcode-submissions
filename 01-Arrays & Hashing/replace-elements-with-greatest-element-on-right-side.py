# Replace Elements With Greatest Element On Right Side (Easy)
# https://neetcode.io/problems/replace-elements-with-greatest-element-on-right-side/question

class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        greatest = arr[-1]
        arr[-1] = -1
        for i in range(len(arr) - 2, -1, -1):
            curr = arr[i]
            arr[i] = greatest
            greatest = max(greatest, curr)
        return arr
