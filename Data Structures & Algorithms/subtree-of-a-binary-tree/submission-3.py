# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        def isSame(node, newlist):
            if not node:
                return newlist.append(None)
            
            left = isSame(node.left, newlist)
            right = isSame(node.right, newlist)

            newlist.append(node.val)
            return newlist
        
        def search(node, searchnode):
            if not node:
                return False

            if node.val == searchnode.val:
                newlist1 = []
                newlist2 = []

                isSame(node, newlist1)
                isSame(searchnode, newlist2)

                if newlist1 == newlist2:
                    return True
                
            left = search(node.left, searchnode)
            right = search(node.right, searchnode)

            return left or right

        return search(root, subRoot)
        return result
