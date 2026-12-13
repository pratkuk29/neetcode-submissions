# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:

        def passTree(node):
            if not node:
                return 0
            
            left = passTree(node.left)
            if left == -1:
                return -1
            right = passTree(node.right)
            if right == -1:
                return -1
            
            diff = abs(right - left)
            if diff > 1:
                return -1

            return 1 + max(left, right)
            
        result = passTree(root)
        
        if result != -1:
            return True
        else:
            return False
