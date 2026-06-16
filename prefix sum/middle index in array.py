from typing import List


class Solution:
    def findMiddleIndex(self, nums: List[int]) -> int:
        """
        Find the leftmost middle index where the sum of elements on the left
        is equal to the sum of elements on the right.
        """

        # Step 1: Build prefix sum array
        prefix_arr = self.prefix_sum(nums)
        total = prefix_arr[-1]  # total sum of nums

        # Step 2: Check each index
        for i in range(len(nums)):
            # Left sum is sum of elements before index i
            leftsum = prefix_arr[i - 1] if i > 0 else 0
            # Right sum is total minus sum up to index i
            rightsum = total - prefix_arr[i]

            # If both sums match, return this index
            if leftsum == rightsum:
                return i

        # Step 3: If no index satisfies, return -1
        return -1

    def prefix_sum(self, nums: List[int]) -> List[int]:
        """
        Build prefix sum array where prefix[i] = sum of nums[0..i].
        """
        prefix_arr = [0] * len(nums)
        prefix_arr[0] = nums[0]
        for i in range(1, len(nums)):
            prefix_arr[i] = prefix_arr[i - 1] + nums[i]
        return prefix_arr


# ---------------- Example Runs ----------------
sol = Solution()

print(sol.findMiddleIndex([2, 3, -1, 8, 4]))  # Output: 3
# Explanation: left sum at index 3 = 2+3+(-1)=4, right sum = 4


