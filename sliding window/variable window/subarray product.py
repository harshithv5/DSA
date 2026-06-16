from typing import List

class Solution:
    def numSubarrayProductLessThanK(self, nums: List[int], k: int) -> int:
        if k <= 1:  # no product can be < k if k <= 1
            return 0

        left = 0
        product = 1
        count = 0

        for right in range(len(nums)):
            product *= nums[right]

            # shrink window until product < k
            while product >= k:
                product //= nums[left]
                left += 1

            # all subarrays ending at `right` are valid
            count += (right - left + 1)

            # Debug print to see how it works
            print(f"Window nums[{left}:{right+1}] = {nums[left:right+1]}, "
                  f"count added = {right-left+1}, total = {count}")

        return count


# Example Run
nums = [10, 5, 2, 6]
k = 100
sol = Solution()
print("Final Result:", sol.numSubarrayProductLessThanK(nums, k))
