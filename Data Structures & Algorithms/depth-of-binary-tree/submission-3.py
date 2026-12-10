# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        maxCount = 0
        count = 0

        def depth(node, count):
            nonlocal maxCount
            if not node:
                return 
            
            if count > maxCount:
                maxCount = count
            
            depth(node.left, count + 1)
            depth(node.right, count + 1)

        depth(root, 1)
        return maxCount