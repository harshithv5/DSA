from typing import List


class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        left = 0
        count = 0  # number of zeros in current window
        length = 0

        for right in range(len(nums)):
            if nums[right] == 0:
                count += 1

            # shrink window until it's valid
            while count > k:
                if nums[left] == 0:
                    count -= 1
                left += 1

            # window [left..right] is valid now
            length = max(length, right - left + 1)

            # Debug print
            print(f"Window [{left}:{right}] -> {nums[left:right + 1]}, count_zeros={count}, length={length}")

        return length


# Example test
nums = [1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0]
k = 2
print("Result:", Solution().longestOnes(nums, k))  # Expected 6
