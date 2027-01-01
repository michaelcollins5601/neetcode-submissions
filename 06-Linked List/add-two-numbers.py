# Add Two Numbers (Medium)
# https://neetcode.io/problems/add-two-numbers/question

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        cur1, cur2, prev = l1, l2, None
        carry = 0
        while cur1 and cur2:
            digit = cur1.val + cur2.val + carry
            if digit >= 10:
                digit %= 10
                carry = 1
            else:
                carry = 0
            cur1.val = digit
            prev = cur1
            cur1 = cur1.next
            cur2 = cur2.next
                    

        if cur2:
            prev.next = cur2
            cur1 = cur2
        while cur1:
            digit = cur1.val + carry
            if digit >= 10:
                digit %= 10
                carry = 1
            else:
                carry = 0
            cur1.val = digit
            prev = cur1
            cur1 = cur1.next
        
        if carry:
            prev.next = ListNode(1)

        return l1
        
            

         





