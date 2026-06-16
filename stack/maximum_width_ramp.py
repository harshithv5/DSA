from typing import List

class Solution:
    def maxWidthRamp(self, nums: List[int]) -> int:
        n = len(nums)
        stack = []

        # build decreasing stack
        for i in range(n):
            if not stack or nums[i] < nums[stack[-1]]:
                stack.append(i)

        max_width = 0
        # traverse from right to left
        for j in range(n - 1, -1, -1):
            while stack and nums[j] >= nums[stack[-1]]:
                max_width = max(max_width, j - stack.pop())
        return max_width


if __name__ == "__main__":
    print(Solution().maxWidthRamp([6,0,8,2,1,5]))  # 4
