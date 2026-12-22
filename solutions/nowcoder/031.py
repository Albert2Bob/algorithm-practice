# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def isSymmetrical(self, pRoot: TreeNode) -> bool:
        def is_mirror(left: TreeNode, right: TreeNode) -> bool:
            # 两个节点都为空，对称
            if not left and not right:
                return True
            # 只有一个为空，或节点值不相等，不对称
            if not left or not right or left.val != right.val:
                return False
            # 递归比较外侧和内侧节点
            return is_mirror(left.left, right.right) and is_mirror(left.right, right.left)

        if not pRoot:
            return True
        return is_mirror(pRoot.left, pRoot.right)