# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        
        def inorder(node):
            if not node:
                return

            temp = TreeNode
            temp = node.left
            node.left = node.right
            node.right = temp
            inorder(node.left)
            inorder(node.right)
        
        inorder(root)
        return root

