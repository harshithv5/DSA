from typing import List

class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left = 0
        right = len(numbers) - 1

        while left < right:
            total = numbers[left] + numbers[right]
            if total == target:
                return [left + 1, right + 1]  # 1-based indexing
            elif total > target:
                right -= 1
            else:
                left += 1

# Example usage

sol = Solution()
nums = [2, 7, 11, 15]
target = 9
result = sol.twoSum(nums, target)
print("Indices (1-based):", result)


