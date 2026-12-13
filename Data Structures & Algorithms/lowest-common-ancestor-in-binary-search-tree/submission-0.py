# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        
        #add node im on first to list
        def helper(node, newlist, val):
            if not node:
                return False
            
            newlist.append(node)

            if node == val:
                return True

            left = helper(node.left, newlist, val)
            right = helper(node.right, newlist, val)

            if not left and not right:
                newlist.pop()
                return False
            else:
                return True

        newlist1 = []
        newlist2 = []

        pval = helper(root, newlist1, p)
        qval = helper(root, newlist2, q)
        print(pval, qval)

        i = 0
        while i < len(newlist1) and i < len(newlist2) and newlist1[i] == newlist2[i]:
            i += 1

        return newlist1[i-1] 


