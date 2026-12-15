# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if root is None:
            return []
        # Put the root node at the first spot in the queue
        q = deque([root])
        ret = []

        while q:
            # Current level list to add node vals to for building return array
            level = []
            # Freeze the length
            cur_len = len(q)
            # This works becuase the len(q) runs ONCE, so this is not adding to the amount
            # of iterations evne though we append to the queue.
            for i in range(cur_len):
                cur_node = q.popleft()
                # We are at the right most node in the layer
                if i == cur_len - 1:
                    ret.append(cur_node.val)

                level.append(cur_node.val)
                if cur_node.left:
                    q.append(cur_node.left)
                if cur_node.right:
                    q.append(cur_node.right)
        return ret
            