from collections import defaultdict
from typing import List

class Solution:
    def maximumSubarraySum(self, nums: List[int], k: int) -> int:
        # Initialize pointers and variables
        left = 0                  # Left boundary of the sliding window
        currsum = 0               # Current sum of elements in the window
        maxsum = 0                # Maximum sum found so far
        freq = defaultdict(int)   # Frequency map to count elements in the window

        # Expand the window with "right" pointer
        for right in range(len(nums)):
            # 1. Add the new element into the window
            currsum += nums[right]
            freq[nums[right]] += 1

            # 2. If window size > k, shrink from the left
            if right - left + 1 > k:
                # Remove the leftmost element from sum
                currsum -= nums[left]
                # Reduce its frequency
                freq[nums[left]] -= 1
                # If frequency becomes 0, remove it from dict
                if freq[nums[left]] == 0:
                    del freq[nums[left]]
                # Slide the left pointer
                left += 1

            # 3. Check if current window is valid
            # Condition A: window size == k
            # Condition B: number of distinct elements == k
            # (this ensures all elements are unique)
            if right - left + 1 == k and len(freq) == k:
                maxsum = max(maxsum, currsum)

        return maxsum


# ------------------ Example Execution ------------------
nums = [1, 5, 4, 2, 9, 9, 9]
k = 3
sol = Solution()
print(sol.maximumSubarraySum(nums, k))
# Expected Output = 15
# Explanation: Valid subarrays = [1,5,4] (sum=10), [5,4,2] (sum=11), [4,2,9] (sum=15)
