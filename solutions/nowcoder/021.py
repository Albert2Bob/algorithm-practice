class Solution:
    def minNumberInRotateArray(self, nums: List[int]) -> int:
        left, right = 0, len(nums) - 1

        while left < right:
            mid = (left + right) // 2
            if nums[mid] > nums[right]:
                # 最小值一定在 mid 右侧
                left = mid + 1
            elif nums[mid] < nums[right]:
                # 最小值在 mid 或其左侧
                right = mid
            else:
                # 存在重复元素，安全缩小右边界
                right -= 1

        return nums[left]