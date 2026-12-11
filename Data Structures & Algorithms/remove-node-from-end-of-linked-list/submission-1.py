# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        prev = head

        for i in range(n):
            if not prev:
                break
            prev = prev.next
        
        curr = head

        if not prev:
            return head.next

        while prev and prev.next:
            prev = prev.next
            curr = curr.next
        
        curr.next = curr.next.next

        return head            