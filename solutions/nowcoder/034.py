class Solution:
    def __init__(self):
        self.pre = float('-inf')

    def isValidBST(self, root: TreeNode) -> bool:
        if not root:
            return True

        if not self.isValidBST(root.left):
            return False

        if root.val <= self.pre:
            return False
        self.pre = root.val

        return self.isValidBST(root.right)