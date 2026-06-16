from typing import List

class Solution:
    def maxProductSubarray(self, nums: List[int]) -> (int, List[int]):
        curr_max = curr_min = nums[0]
        start_max = start_min = 0

        result = nums[0]
        best_start = best_end = 0

        for i in range(1, len(nums)):
            num = nums[i]

            # If num is negative, swap max and min
            if num < 0:
                curr_max, curr_min = curr_min, curr_max
                start_max, start_min = start_min, start_max

            # Update curr_max
            if num > curr_max * num:
                curr_max = num
                start_max = i
            else:
                curr_max = curr_max * num

            # Update curr_min
            if num < curr_min * num:
                curr_min = num
                start_min = i
            else:
                curr_min = curr_min * num

            # Update global best
            if curr_max > result:
                result = curr_max
                best_start, best_end = start_max, i

        # Return both the max product and the window
        return result, nums[best_start:best_end+1]


# ---------------- Example Runs ----------------
sol = Solution()
print(sol.maxProductSubarray([2,3,-2,4]))     # (6, [2, 3])
print(sol.maxProductSubarray([-2,0,-1]))      # (0, [0])
print(sol.maxProductSubarray([-2,-3,7]))      # (42, [-2, -3, 7])
