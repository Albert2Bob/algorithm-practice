# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def Mirror(self, pRoot: TreeNode) -> TreeNode:
        if not pRoot:
            return None

        # 交换当前节点的左右子树
        pRoot.left, pRoot.right = pRoot.right, pRoot.left

        # 递归处理左右子树
        self.Mirror(pRoot.left)
        self.Mirror(pRoot.right)

        return pRoot