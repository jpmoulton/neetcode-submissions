# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        self.balanced = True
        self.height(root)

        return self.balanced
    
    def height(self, root):
        # Root is none when we traverse left/right from a leaf (no children :P)
        if root is None:
            return 0

        # Recursive calls - For this particular node, get the height of the left branches and right branches
        left = self.height(root.left)
        # Get the height of the right side:
        right = self.height(root.right)

        # If the height differs by more than one (i.e, it's not 0 or 1) then this shit not be balanced.
        if abs(left - right) > 1:
            self.balanced = False
        
        # Return 1 + max of left/right to get the max height so the parent node can get heights for claculating
        return 1 + max(left, right)



        