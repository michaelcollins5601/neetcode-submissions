# Merge K Sorted Lists (Hard)
# https://neetcode.io/problems/merge-k-sorted-linked-lists/question

class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if len(lists) == 0:
            return None

        def mergeTwoLists(l1, l2):
            cur = dummy = ListNode(0)
            while l1 and l2:
                if l1.val < l2.val:
                    cur.next = l1
                    l1 = l1.next
                else:
                    cur.next = l2
                    l2 = l2.next
                cur = cur.next
            cur.next = l1 or l2

            return dummy.next

        def mergeKLists(left, right):
            if left == right:
                return lists[left]
                
            mid = (left + right) // 2
            cur_left = mergeKLists(left, mid)
            cur_right = mergeKLists(mid + 1, right)

            return mergeTwoLists(cur_left, cur_right)

        return mergeKLists(0, len(lists) - 1)
        
