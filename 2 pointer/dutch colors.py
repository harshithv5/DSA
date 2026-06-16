from typing import List

class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Two-pass, two-pointer approach.
        """
        left = 0
        right = len(nums) - 1

        # First pass: move all 0s to the front
        for i in range(len(nums)):
            if nums[i] == 0:
                nums[i], nums[left] = nums[left], nums[i]
                left += 1

        # Second pass: move all 2s to the end
        for i in range(len(nums)-1, -1, -1):
            if nums[i] == 2:
                nums[i], nums[right] = nums[right], nums[i]
                right -= 1

# Example usage

nums = [2, 0, 2, 1, 1, 0]
Solution().sortColors(nums)
print("Sorted Colors:", nums)
