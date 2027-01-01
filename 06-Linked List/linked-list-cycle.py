# Linked List Cycle (Easy)
# https://neetcode.io/problems/linked-list-cycle-detection/question

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        Tortoise = head
        Hare = head
        
        while Hare and Hare.next:
            Tortoise = Tortoise.next
            Hare = Hare.next.next
            
            if Tortoise == Hare:
                return True
                
        return False
