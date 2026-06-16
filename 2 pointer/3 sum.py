from typing import List


class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        nums.sort()  # Sort the array to apply two-pointer technique
        result = []

        for i in range(len(nums)):

            # Skip duplicate values for the fixed element
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            j = i + 1
            k = len(nums) - 1

            while j < k:
                total = nums[i] + nums[j] + nums[k]

                if total < 0:
                    j += 1  # Need a bigger sum, move left pointer right
                elif total > 0:
                    k -= 1  # Need a smaller sum, move right pointer left
                else:
                    # Found a triplet
                    result.append([nums[i], nums[j], nums[k]])

                    j += 1
                    k -= 1  # ✅ Move both pointers

                    # Skip duplicates for j
                    while j < k and nums[j] == nums[j - 1]:
                        j += 1

                    # Skip duplicates for k
                    while j < k and nums[k] == nums[k + 1]:
                        k -= 1

        return result
