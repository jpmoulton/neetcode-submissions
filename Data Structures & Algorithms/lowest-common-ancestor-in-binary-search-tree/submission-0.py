# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        cur = root

        while cur:
            # Both p and q are greater than cur, we need to go right subtreee
            if p.val > cur.val and q.val > cur.val:
                cur = cur.right
            # If both p and q and less than cur, we know we need to go to the left subtreee
            elif p.val < cur.val and q.val < cur.val:
                cur = cur.left
            # This is success case, basically it makes logically
            # p.val and q.val - one is greater than cur.val and one is less than cur.val
            else:
                return cur
                