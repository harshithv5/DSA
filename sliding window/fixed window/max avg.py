from typing import List

class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        # Convert average condition to sum condition
        required_sum = k * threshold
        count = 0

        # First window sum
        window_sum = sum(arr[:k])

        if window_sum >= required_sum:
            count += 1

        # Slide the window
        for i in range(k, len(arr)):
            # Add new element, remove the element that went out of the window
            window_sum += arr[i] - arr[i - k]
            if window_sum >= required_sum:
                count += 1

        return count


# ---------- Test Cases ----------
sol = Solution()

# Example 1
arr = [2,2,2,2,5,5,5,8]
k = 3
threshold = 4
print(sol.numOfSubarrays(arr, k, threshold))
# Expected Output: 3

# Example 2
arr = [1,1,1,1,1]
k = 1
threshold = 1
print(sol.numOfSubarrays(arr, k, threshold))
# Expected Output: 5

# Example 3
arr = [11,13,17,23,29,31,7,5,2,3]
k = 3
threshold = 5
print(sol.numOfSubarrays(arr, k, threshold))
# Expected Output: 6
