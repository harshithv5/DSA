from typing import List

class Solution:
    def nextPermutation(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)

        # Step 1: find first decreasing element from right
        i = n - 2
        while i >= 0 and nums[i] >= nums[i+1]:
            print(i)
            i -= 1

        if i >= 0:
            # Step 2: find element just bigger than nums[i]
            j = n - 1
            while nums[j] <= nums[i]:
                print(j)
                j -= 1
            # Step 3: swap
            nums[i], nums[j] = nums[j], nums[i]
            print(nums)

        # Step 4: reverse suffix
        nums[i+1:] = reversed(nums[i+1:])

# ---------- Example Usage ----------
nums = [2, 3, 1]
Solution().nextPermutation(nums)
print(nums)   # Output: [3, 1, 2]

nums = [3, 2, 1]
Solution().nextPermutation(nums)
print(nums)