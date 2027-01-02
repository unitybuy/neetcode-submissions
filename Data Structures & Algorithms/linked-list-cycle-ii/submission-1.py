# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        slow = head
        visited = set()
        while slow and slow.next:
            visited.add(slow)
            slow = slow.next
            if slow in visited:
                return slow
        return None
