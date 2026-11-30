# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # need to walk to the halfway point - O(n)
        # reverse the list - O(n)
        # the do left, right, left, right until meet. - O(n)


        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        prev = None
        cur = slow.next
        slow.next = None

        while cur:
            tmp = cur.next
            cur.next = prev
            prev = cur
            cur = tmp
        
        left, right = head, prev
        while right:
            tmp1 = left.next
            tmp2 = right.next
            left.next = right
            left = tmp1
            right.next = left
            right = tmp2
        
        


        
        


