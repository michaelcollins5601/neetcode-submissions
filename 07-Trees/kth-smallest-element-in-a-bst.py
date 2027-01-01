# Kth Smallest Element in a BST (Medium)
# https://neetcode.io/problems/kth-smallest-integer-in-bst/question

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        curr = root

        while curr:
            if curr.left is None:
                k -= 1
                if k == 0:
                    return curr.val
                curr = curr.right
            else:
                pre = curr.left
                while pre.right is not None and pre.right is not curr:
                    pre = pre.right

                if pre.right is None:
                    pre.right = curr
                    curr = curr.left
                else:
                    pre.right = None
                    k -= 1
                    if k == 0:
                        return curr.val
                    curr = curr.right


