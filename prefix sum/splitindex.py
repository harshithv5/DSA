from typing import List


# -------------------------
# Version 1: Prefix Array
# -------------------------
class SolutionPrefix:
    def waysToSplitArray(self, nums: List[int]) -> int:
        prefix = self.prefix_sum(nums)
        total = prefix[-1]
        count = 0

        for i in range(len(nums) - 1):  # stop at n-2
            leftsum = prefix[i]
            rightsum = total - leftsum
            if leftsum >= rightsum:
                count += 1
        return count

    def prefix_sum(self, nums: List[int]) -> List[int]:
        prefix = [0] * len(nums)
        prefix[0] = nums[0]
        for i in range(1, len(nums)):
            prefix[i] = prefix[i - 1] + nums[i]
        return prefix


# -------------------------
# Version 2: Running Sum (Optimized O(1) space)
# -------------------------
class SolutionOptimized:
    def waysToSplitArray(self, nums: List[int]) -> int:
        total = sum(nums)
        leftsum = 0
        count = 0

        for i in range(len(nums) - 1):  # stop at n-2
            leftsum += nums[i]
            rightsum = total - leftsum
            if leftsum >= rightsum:
                count += 1
        return count


# -------------------------
# Test Both
# -------------------------
nums1 = [10, 4, -8, 7]
nums2 = [2, 3, 1, 0]

sol_prefix = SolutionPrefix()
sol_optimized = SolutionOptimized()

print("Prefix Array Version:")
print(f"Input {nums1} → {sol_prefix.waysToSplitArray(nums1)}")  # Expected 2
print(f"Input {nums2} → {sol_prefix.waysToSplitArray(nums2)}")  # Expected 2

print("\nOptimized Version:")
print(f"Input {nums1} → {sol_optimized.waysToSplitArray(nums1)}")  # Expected 2
print(f"Input {nums2} → {sol_optimized.waysToSplitArray(nums2)}")  # Expected 2")
