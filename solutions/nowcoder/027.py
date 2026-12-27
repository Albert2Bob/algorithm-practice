from collections import deque
from typing import List


# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def Print(self, pRoot: TreeNode) -> List[List[int]]:
        if not pRoot:
            return []

        res = []
        queue = deque([pRoot])
        left_to_right = True

        while queue:
            level = []
            for _ in range(len(queue)):
                node = queue.popleft()
                level.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)

            # 偶数层（从右到左）反转当前层结果
            if not left_to_right:
                level.reverse()
            res.append(level)
            left_to_right = not left_to_right

        return res