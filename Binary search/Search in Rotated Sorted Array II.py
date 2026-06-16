from typing import List

class Solution:
    def search(self, nums: List[int], target: int) -> bool:

        def binary_search(left, right):
            # 1️⃣ Base case: if the search range is invalid, stop
            if left > right:
                return False

            mid = (left + right) // 2

            # 2️⃣ If found, return True
            if nums[mid] == target:
                return True

            # 3️⃣ Handle duplicates (we can’t decide which half is sorted)
            if nums[left] == nums[mid] == nums[right]:
                return binary_search(left + 1, right - 1)

            # 4️⃣ Left half sorted
            elif nums[left] <= nums[mid]:
                if nums[left] <= target < nums[mid]:
                    # Search only in left half
                    return binary_search(left, mid - 1)
                else:
                    # Search only in right half
                    return binary_search(mid + 1, right)

            # 5️⃣ Right half sorted
            else:
                if nums[mid] < target <= nums[right]:
                    return binary_search(mid + 1, right)
                else:
                    return binary_search(left, mid - 1)

        # initial call on entire array
        return binary_search(0, len(nums) - 1)


# ✅ Example Test Cases
obj = Solution()
print(obj.search([2,5,6,0,0,1,2], 0))  # Output: True
print(obj.search([2,5,6,0,0,1,2], 3))  # Output: False
print(obj.search([1,1,1,1,1,3,1], 3))  # Output: True
