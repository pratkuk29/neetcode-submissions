# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        depth_level = {}
        level = 0

        #need to get list version of treenode
        def helper(node, depth_level, depth):
            if not node:
                return depth_level

            if depth not in depth_level:
                depth_level[depth] = [node.val]
            else:
                depth_level[depth].append(node.val)
             
            left = helper(node.left, depth_level, depth + 1)
            right = helper(node.right, depth_level, depth + 1)

            return depth

        helper(root, depth_level, level)

        treelist = []

        for keys in depth_level.values():
            treelist.append(keys)
        
        return treelist


        #then iterate through n*2 to add to a list for each level