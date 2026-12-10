# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None
#
# 代码中的类名、方法名、参数名已经指定，请勿修改，直接返回方法规定的值即可
#
#
# @param preOrder int整型一维数组
# @param vinOrder int整型一维数组
# @return TreeNode类
#
class Solution:
    def build(self, pre, preleft, preright, inLeft, inRight, indexMap):
        if preleft > preright:
            return None
        rootVal = pre[preleft]
        root = TreeNode(rootVal)

        rootIndex = indexMap[rootVal]
        leftSize = rootIndex - inLeft

        root.left = self.build(pre, preleft + 1, preleft + leftSize, inLeft, rootIndex - 1, indexMap)
        root.right = self.build(pre, preleft + leftSize + 1, preright, rootIndex + 1, inRight, indexMap)
        return root

    def reConstructBinaryTree(self, preOrder: List[int], vinOrder: List[int]) -> TreeNode:
        # write code here
        if preOrder is None or vinOrder is None:
            return None

        indexMap = dict()
        for i in range(0, len(vinOrder)):
            indexMap[vinOrder[i]] = i
        return self.build(preOrder, 0, len(preOrder) - 1, 0, len(vinOrder) - 1, indexMap)