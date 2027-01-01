# Reverse Nodes in K Group (Hard)
# https://neetcode.io/problems/reverse-nodes-in-k-group/question

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        def reverse(head: Optional[ListNode]):
            node1, node2 = head, None

            while node1:
                temp = node1
                node1 = node1.next
                temp.next = node2
                node2 = temp

        cur = dummy = ListNode(0, head)
        while True:
            prev_k = cur # previous group ptr
            start = cur.next # start of current k group
            for i in range(k):
                if cur:
                    cur = cur.next
            if cur:
                end = cur # end of current k group
                next_k = end.next # next group ptr

                end.next = None
                reverse(start) # reverse current kGroup
                start, end = end, start

                prev_k.next, end.next = start, next_k

                cur = end
            else:
                return dummy.next




