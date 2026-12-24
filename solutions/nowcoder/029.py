# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def hasPathSum(self, root: TreeNode, sum: int) -> bool:
        if not root:
            return False

        # 到达叶子节点，判断剩余和是否等于当前节点值
        if not root.left and not root.right:
            return root.val == sum

        # 递归检查左子树或右子树
        remain = sum - root.val
        return self.hasPathSum(root.left, remain) or self.hasPathSum(root.right, remain)