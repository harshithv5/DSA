from typing import List

class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Move all zeros in the list to the end while maintaining the order of non-zero elements.
        This function modifies the input list in-place and returns nothing.
        """
        slow = 0  # Pointer to track position to place the next non-zero element

        for fast in range(len(nums)):
            if nums[fast] != 0:
                nums[slow], nums[fast] = nums[fast], nums[slow]
                print(nums)
                slow += 1



nums = [4,2,0, 3, 12]
Solution().moveZeroes(nums)
print(nums)  # Output: [1, 3, 12, 0, 0]
