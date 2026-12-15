# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


from collections import deque

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:

        if root is None:
            return []
        # Put the root node at the first spot in the queue
        q = deque([root])
        ret = []

        while q:
            # Current level list to add node vals to for building return array
            level = []

            for _ in range(len(q)):
                cur_node = q.popleft()
                level.append(cur_node.val)
                if cur_node.left:
                    q.append(cur_node.left)
                if cur_node.right:
                    q.append(cur_node.right)
            ret.append(level)
        return ret

            