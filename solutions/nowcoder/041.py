from collections import deque


#
# 代码中的类名、方法名、参数名已经指定，请勿修改，直接返回方法规定的值即可
#
# 求二叉树的右视图
# @param preOrder int整型一维数组 先序遍历
# @param inOrder int整型一维数组 中序遍历
# @return int整型一维数组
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

    def solve(self, preOrder: List[int], inOrder: List[int]) -> List[int]:
        # write code here
        if not preOrder or not inOrder:
            return None
        indexMap = dict()
        for i in range(0, len(inOrder)):
            indexMap[inOrder[i]] = i
        root = self.build(preOrder, 0, len(preOrder) - 1, 0, len(inOrder) - 1, indexMap)

        def getRightView(root):
            queue = deque()
            queue.append(root)
            result = []
            while queue:
                levelSize = len(queue)
                for i in range(0, levelSize):
                    node = queue.popleft()
                    if i == levelSize - 1:
                        result.append(node.val)
                    if node.left:
                        queue.append(node.left)
                    if node.right:
                        queue.append(node.right)
            return result

        return getRightView(root=root)