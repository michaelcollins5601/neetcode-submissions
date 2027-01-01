# Remove Nth Node From End of List (Medium)
# https://neetcode.io/problems/remove-node-from-end-of-linked-list/question

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        fast, slow = head, dummy

        for i in range(n):
            fast = fast.next

        while fast:
            fast = fast.next
            slow = slow.next   
        
        slow.next = slow.next.next
        
        return dummy.next
        
