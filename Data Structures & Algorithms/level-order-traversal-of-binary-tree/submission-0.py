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
        queue = deque()
        ret = []

        queue.append([root])

        while queue:
            cur_node_list = queue.pop()
            level_list = []
            children_queue_list = []
            for node in cur_node_list:
                level_list.append(node.val)
                if node.left:
                    children_queue_list.append(node.left)
                if node.right:
                    children_queue_list.append(node.right)
            if level_list:
                ret.append(level_list)

            if children_queue_list:
                queue.append(children_queue_list)
        
        return ret

            