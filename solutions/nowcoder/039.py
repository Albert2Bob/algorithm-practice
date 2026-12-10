from re import split
from collections import deque


# -*- coding:utf-8 -*-
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None
class Solution:
    def Serialize(self, root):
        # write code here
        res = []

        def dfs(root):
            if root is None:
                res.append("#")
                return
            res.append(root.val)
            dfs(root.left)
            dfs(root.right)

        dfs(root)
        return ",".join(str(re) for re in res)

    def Deserialize(self, s):
        # write code here

        if s is None:
            return None
        vals = deque(s.split(','))

        def dfs():
            val = vals.popleft()
            if val == "#":
                return None
            new_val = int(val)
            node = TreeNode(new_val)
            node.left = dfs()
            node.right = dfs()
            return node

        return dfs()