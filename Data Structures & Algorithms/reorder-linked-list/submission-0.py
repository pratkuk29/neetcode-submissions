# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        
        slow = head
        fast = head.next

        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next

        second = slow.next
        slow.next = None #cut off first half from second

        #reversing 2nd half of linked list
        prev = None
        curr = second
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        #2 linked lists curr & head
        first = head
        second = prev
        

        while second:
            tmp_next1 = first.next
            tmp_next2 = second.next
            first.next = second
            second.next = tmp_next1
            first = tmp_next1
            second = tmp_next2

        return


                




            


