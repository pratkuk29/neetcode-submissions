# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        
        #have to compare .val of p and q at each traversal
        newlist1 = []
        newlist2 = []
        
        def moveThru(node, newlist):
            if not node:
                newlist.append(None)
                return newlist

            left = moveThru(node.left, newlist)
            right = moveThru(node.right, newlist)

            newlist.append(node.val)
            print(newlist)
            return newlist


        
        plist = moveThru(p, newlist1)
        qlist = moveThru(q, newlist2)

        if plist == qlist:
            return True
        else:
            return False