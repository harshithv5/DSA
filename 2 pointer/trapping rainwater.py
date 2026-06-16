from typing import List

class Solution:
    def trap(self, height: List[int]) -> int:
        left, right = 0, len(height) - 1
        left_max, right_max = 0, 0
        trapped = 0

        # Process until pointers meet
        while left < right:
            # Decide which side to process (smaller height side)
            if height[left] < height[right]:
                # If current bar is taller than or equal to left_max, update left_max
                if height[left] >= left_max:
                    left_max = height[left]
                else:
                    # Otherwise, water can be trapped here
                    trapped += left_max - height[left]
                left += 1  # move left pointer inward
            else:
                # If current bar is taller than or equal to right_max, update right_max
                if height[right] >= right_max:
                    right_max = height[right]
                else:
                    # Otherwise, water can be trapped here
                    trapped += right_max - height[right]
                right -= 1  # move right pointer inward

        return trapped


# ------------------------
# Example 1
print(Solution().trap([0,1,0,2,1,0,1,3,2,1,2,1]))  # Expected 6

# Example 2
print(Solution().trap([4,2,0,3,2,5]))  # Expected 9
