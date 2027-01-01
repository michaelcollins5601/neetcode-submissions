# Word Search II (Hard)
# https://neetcode.io/problems/search-for-word-ii/question

class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = None

    def addWord(self, word: str) -> None:
        node = self
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.word = word

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        res = []
        root = TrieNode()

        for word in words:
            root.addWord(word)

        len_rows, len_cols = len(board), len(board[0])

        def dfs(r, c, node):
            if r < 0 or r >= len_rows or c < 0 or c >= len_cols or board[r][c] == "":
                return

            ch = board[r][c]

            if ch not in node.children:
                return

            next_node = node.children[ch]

            if next_node.word is not None:
                res.append(next_node.word)
                next_node.word = None

            board[r][c] = ""

            dfs(r + 1, c, next_node)
            dfs(r - 1, c, next_node)
            dfs(r, c + 1, next_node)
            dfs(r, c - 1, next_node)

            board[r][c] = ch

        for row in range(len_rows):
            for col in range(len_cols):
                dfs(row, col, root)

        return res
