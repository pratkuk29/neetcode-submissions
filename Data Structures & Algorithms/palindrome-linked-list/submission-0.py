# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        
        slow = head
        fast = head

        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next

        prev = None
        curr = slow
        next_node = curr.next

        while curr != None:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node

        front = head
        back = prev
        while back is not None:
            if front.val != back.val:
                return False
            front = front.next
            back = back.next

        return True
        


        
