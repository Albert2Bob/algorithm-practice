# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def Convert(self, pRootOfTree: TreeNode) -> TreeNode:
        if not pRootOfTree:
            return None

        self.head = None
        self.pre = None

        def inorder(cur: TreeNode):
            if not cur:
                return
            # 1. 递归遍历左子树
            inorder(cur.left)

            # 2. 处理当前节点：连接 pre 与 cur
            if not self.pre:
                # 最左侧节点即为双向链表的头节点
                self.head = cur
            else:
                self.pre.right = cur
                cur.left = self.pre
            self.pre = cur

            # 3. 递归遍历右子树
            inorder(cur.right)

        inorder(pRootOfTree)
        return self.head