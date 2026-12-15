# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        self.balanced = True
        
        self.traverse(root)

        return self.balanced
    def traverse(self, root):
        if root is None:
            return True

        left = self.traverse(root.left)
        right = self.traverse(root.right)

        if abs(left - right) != 1 and left - right != 0:
            self.balanced = False
        return 1 + max(left, right)



        