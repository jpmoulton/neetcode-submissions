# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        
        if root is None:
            return False
        
        if self.isSameTree(root, subRoot):
            return True

        left = self.isSubtree(root.left, subRoot)
        right = self.isSubtree(root.right, subRoot)

        return left or right

    def isSameTree(self, root, subroot):
        if root is None and subroot is None:
            return True
        
        if root is None and subroot is not None:
            return False

        if root is not None and subroot is None:
            return False

        if root.val != subroot.val:
            return False
        
        return self.isSameTree(root.left, subroot.left) and self.isSameTree(root.right, subroot.right)