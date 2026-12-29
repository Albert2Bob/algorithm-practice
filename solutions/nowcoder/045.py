from collections import deque
from typing import List


class Solution:
    def maxInWindows(self, num: List[int], size: int) -> List[int]:
        n = len(num)

        # 1. 处理边界条件：窗口大小为 0 或大于数组长度时返回空列表
        if size == 0 or size > n:
            return []

        result = []  # 存放每个滑动窗口的最大值
        q = deque()  # 单调递减双端队列，存储数组下标

        # 2. 遍历数组
        for i in range(n):
            # 步骤 A：队尾出队，淘汰所有小于等于当前值的元素，保持队列单调递减
            while q and num[q[-1]] <= num[i]:
                q.pop()

            # 步骤 B：当前元素下标入队
            q.append(i)

            # 步骤 C：队首出队，移除已经滑出当前窗口左边界的元素
            if q[0] <= i - size:
                q.popleft()

            # 步骤 D：当窗口完全形成后，队首元素即为当前窗口的最大值
            if i >= size - 1:
                result.append(num[q[0]])

        return result


if __name__ == "__main__":
    sol = Solution()
    print(sol.maxInWindows([2, 3, 4, 2, 6, 2, 5, 1], 3))  # 输出: [4, 4, 6, 6, 6, 5]
    print(sol.maxInWindows([9, 10, 9, -7, -3, 8, 2, -6], 5))  # 输出: [10, 10, 9, 8]
    print(sol.maxInWindows([1, 2, 3, 4], 5))  # 输出: []