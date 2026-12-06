# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        #store the next until one of the counts of a node is 2, unless it goes to None

        curr = head
        tracker = {}

        while curr is not None:
            tracker[curr] = tracker.get(curr, 0) + 1

            if tracker[curr] == 2:
                return True 
            
            curr = curr.next

        return False
            
            
            
            