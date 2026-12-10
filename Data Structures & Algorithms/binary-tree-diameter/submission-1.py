# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        maxCount = 0
        
        def helper(node):
            nonlocal maxCount
            if not node:
                return 0

            left = helper(node.left)
            right = helper(node.right)

            if left + right > maxCount:
                maxCount = left + right
            
            return 1 + max(left, right)
        
        helper(root)
        return maxCount

