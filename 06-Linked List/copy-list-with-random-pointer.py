# Copy List With Random Pointer (Medium)
# https://neetcode.io/problems/copy-linked-list-with-random-pointer/question

"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None

        # 1) weave: A -> A' -> B -> B' -> ..
        cur = head
        while cur:
            copy = Node(cur.val, cur.next)
            cur.next = copy
            cur = copy.next

        # 2) set random
        cur = head
        while cur:
            if cur.random:
                cur.next.random = cur.random.next
            cur = cur.next.next

        # 3) detach
        dummy = Node(0)
        copy_cur = dummy # the copy list pointer
        cur = head # original list pointer
        while cur:
            copy = cur.next # node to copy
            copy_cur.next = copy

            cur.next = copy.next # detach the lists
            cur = cur.next
            copy_cur = copy_cur.next

            

        return dummy.next
        
