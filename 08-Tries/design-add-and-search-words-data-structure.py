# Design Add and Search Words Data Structure (Medium)
# https://neetcode.io/problems/design-word-search-data-structure/question

class TrieNode:
    def __init__(self):
        self.children = {}
        self.end = False

class WordDictionary:
    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.end = True

    def search(self, word: str) -> bool:
        def dfs(i, root):
            node = root

            for j in range(i, len(word)):
                ch = word[j]
                if ch == ".":
                    for child in node.children.values():
                        if dfs(j + 1, child):
                            return True
                    return False
                else:
                    if ch not in node.children:
                        return False
                    node = node.children[ch]
            return node.end

        return dfs(0, self.root)



