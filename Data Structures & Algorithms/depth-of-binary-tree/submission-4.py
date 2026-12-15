# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        return self.countDepth(root)

    def countDepth(self, root) -> int:
        if root is None:
            return 0
        
        left_height = self.countDepth(root.left)
        right_height = self.countDepth(root.right)
        
        return max(left_height, right_height) + 1
