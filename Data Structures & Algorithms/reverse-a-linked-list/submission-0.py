# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head == None or head.next == None:
            return head
        prev = None
        curr = head
        next = head.next
        curr.next = prev
        prev = curr
        while next.next:
            curr = next
            next = next.next
            curr.next = prev
            prev = curr
        curr = next
        curr.next = prev
        return curr
    
                
        