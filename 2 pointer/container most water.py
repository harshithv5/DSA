from typing import List

class Solution:
    def maxArea(self, height: List[int]) -> int:
        left, right = 0, len(height) - 1
        max_area = 0

        while left < right:
            # Calculate current area
            h = min(height[left], height[right])
            w = right - left
            max_area = max(max_area, h * w)

            # Move the pointer from the shorter line
            if height[left] < height[right]:
                left += 1
            else:
                right -= 1

        return max_area


# ----------- Example Execution -----------

# Example 1
nums = [1,8,6,2,5,4,8,3,7]
print("Input:", nums)
print("Max Area:", Solution().maxArea(nums))  # Expected Output: 49

# Example 2
nums = [1,1]
print("\nInput:", nums)
print("Max Area:", Solution().maxArea(nums))  # Expected Output: 1

# Extra test
nums = [4,3,2,1,4]
print("\nInput:", nums)
print("Max Area:", Solution().maxArea(nums))  # Expected Output: 16
