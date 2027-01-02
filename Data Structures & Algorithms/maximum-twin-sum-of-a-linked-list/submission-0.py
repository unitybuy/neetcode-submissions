# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: Optional[ListNode]) -> int:
        slow = fast = head
        curr = head
        stack = []
        queue = []
        while fast.next and fast.next.next:
            stack.append(slow.val)
            slow = slow.next
            fast = fast.next.next
        stack.append(slow.val)
        slow = slow.next
        while slow:
            queue.append(slow.val)
            slow = slow.next
        i = 0
        maxi = 0
        while stack:
            maxi = max(maxi, stack.pop() + queue[i])
            i += 1
        return maxi