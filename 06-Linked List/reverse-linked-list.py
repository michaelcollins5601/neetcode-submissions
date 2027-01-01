# Reverse Linked List (Easy)
# https://neetcode.io/problems/reverse-a-linked-list/question

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        node1 = head
        node2 = None
        while node1:
            temp = node1
            node1 = node1.next
            temp.next = node2
            node2 = temp

        return node2
