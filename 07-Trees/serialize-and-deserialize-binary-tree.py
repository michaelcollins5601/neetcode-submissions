# Serialize and Deserialize Binary Tree (Hard)
# https://neetcode.io/problems/serialize-and-deserialize-binary-tree/question

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:

    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        serialized = []

        def dfs(root):
            if not root:
                serialized.append("n")
                return
            serialized.append(str(root.val))
            dfs(root.left)
            dfs(root.right)

        dfs(root)
        return ",".join(serialized)

    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        deserialized = data.split(",")
        i = 0

        def dfs():
            nonlocal i
            if deserialized[i] == "n":
                i += 1
                return None
            root = TreeNode(int(deserialized[i]))
            i += 1
            root.left = dfs()
            root.right = dfs()
            return root

        return dfs()

