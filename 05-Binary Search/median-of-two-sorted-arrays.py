# Median of Two Sorted Arrays (Hard)
# https://neetcode.io/problems/median-of-two-sorted-arrays/question

class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        A, B = nums1, nums2
        if len(A) > len(B): # make sure A will be smaller
            A, B = B, A 

        m, n = len(A), len(B)
        total = m + n
        half = total // 2
        INF = float("inf")

        left, right = 0, m - 1
        while True:
            mid_A = (left + right) // 2 # half of A
            mid_B = half - mid_A - 2    # half of B

            Aleft  = A[mid_A]     if  mid_A      >= 0 else -INF
            Aright = A[mid_A + 1] if (mid_A + 1) < m  else  INF
            Bleft  = B[mid_B]     if  mid_B      >= 0 else -INF
            Bright = B[mid_B + 1] if (mid_B + 1) < n  else  INF

            if Aleft <= Bright and Bleft <= Aright:
                if total % 2: # odd
                    return min(Aright, Bright)
                else: # even
                    return (max(Aleft, Bleft) + min(Aright, Bright)) / 2

            if Aleft > Bright:
                right = mid_A - 1
            else:
                left = mid_A + 1


