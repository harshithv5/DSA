from typing import List

class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        def findpeak(left, right):
            # Base case: only one element left
            if left == right:
                return left

            mid = (left + right) // 2

            # Compare mid element with its next element
            if nums[mid] < nums[mid + 1]:
                # Peak lies in the right half
                return findpeak(mid + 1, right)
            else:
                # Peak lies in the left half (including mid)
                return findpeak(left, mid)

        return findpeak(0, len(nums) - 1)


# ✅ Example runs

s = Solution()

nums1 = [1, 2, 3, 1]
print(f"Array: {nums1}, Peak index: {s.findPeakElement(nums1)}")

nums2 = [1, 2, 1, 3, 5, 6, 4]
print(f"Array: {nums2}, Peak index: {s.findPeakElement(nums2)}")
