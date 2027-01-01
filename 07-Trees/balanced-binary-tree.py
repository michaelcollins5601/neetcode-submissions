# Balanced Binary Tree (Easy)
# https://neetcode.io/problems/balanced-binary-tree/question

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        self.check_height = True
        
        def height(root):
            if not root or not self.check_height:
                return 0

            L = height(root.left)
            R = height(root.right)

            if abs(L - R) > 1:
                self.check_height = False

            return max(L, R) + 1

        height(root)
        return self.check_height

