class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None


class Solution:
    def IsBalanced_Solution(self, pRoot: TreeNode) -> bool:
        def get_height(node: TreeNode) -> int:
            # 1. 递归出口：空树高度为 0
            if not node:
                return 0

            # 2. 计算左子树高度，若已失衡直接剪枝返回 -1
            left_height = get_height(node.left)
            if left_height == -1:
                return -1

            # 3. 计算右子树高度，若已失衡直接剪枝返回 -1
            right_height = get_height(node.right)
            if right_height == -1:
                return -1

            # 4. 判断当前节点左右子树高度差是否超过 1
            if abs(left_height - right_height) > 1:
                return -1

            # 5. 当前子树平衡，返回其实际高度
            return max(left_height, right_height) + 1

        # 返回值不为 -1 说明整棵树是平衡二叉树
        return get_height(pRoot) != -1