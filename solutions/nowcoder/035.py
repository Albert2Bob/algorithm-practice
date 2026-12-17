from collections import deque

# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def isCompleteTree(self, root: TreeNode) -> bool:
        if not root:
            return True

        # 使用双端队列 deque，保证 popleft() 的时间复杂度为 O(1)
        queue = deque([root])
        has_null = False

        while queue:
            curr = queue.popleft()
            if curr is None:
                has_null = True
            else:
                if has_null:
                    return False
                queue.append(curr.left)
                queue.append(curr.right)

        return True