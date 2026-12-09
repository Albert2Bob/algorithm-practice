# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None
#
# 代码中的类名、方法名、参数名已经指定，请勿修改，直接返回方法规定的值即可
#
#
# @param root TreeNode类
# @param o1 int整型
# @param o2 int整型
# @return int整型
#
class Solution:
    def lowestCommonAncestor(self , root: TreeNode, o1: int, o2: int) -> int:
        # write code here
        answerNode = self.dfs(root,o1,o2)
        return answerNode.val
    def dfs(self,node,o1,o2):
        if node is None or node.val == o1 or node.val == o2:
            return node
        left = self.dfs(node.left,o1,o2)
        right = self.dfs(node.right,o1,o2)

        if left is not None and right is not None:
            return node

        elif left is not None:
            return left
        elif right is not None:
            return right
        return None
