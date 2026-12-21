# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def mergeTrees(self, t1: TreeNode, t2: TreeNode) -> TreeNode:
        # 如果其中一棵树为空，直接返回另一棵树
        if not t1:
            return t2
        if not t2:
            return t1

        # 两个节点都存在，值相加（直接复用 t1，节省空间）
        t1.val += t2.val
        # 递归合并左右子树
        t1.left = self.mergeTrees(t1.left, t2.left)
        t1.right = self.mergeTrees(t1.right, t2.right)

        return t1