# Binary Tree Maximum Path Sum (Hard)
# https://neetcode.io/problems/binary-tree-maximum-path-sum/question

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        max_path = root.val

        def dfs(root):
            nonlocal max_path
            
            if not root:
                return 0

            left = dfs(root.left)
            right = dfs(root.right)

            left, right = max(left, 0), max(right, 0)

            current_path = root.val + left + right
            max_path = max(max_path, current_path)

            return root.val + max(left, right)

        dfs(root)
        return max_path


