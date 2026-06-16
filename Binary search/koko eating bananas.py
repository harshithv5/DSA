import math
from typing import List

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        def canFinish(k):
            hours = 0
            for p in piles:
                hours += math.ceil(p / k)
            return hours <= h

        left, right = 1, max(piles)

        while left < right:
            mid = (left + right) // 2
            if canFinish(mid):
                right = mid
            else:
                left = mid + 1

        return left


# ----------------------------
# 🧪 Example Test Runs
# ----------------------------
if __name__ == "__main__":
    sol = Solution()
    print(sol.minEatingSpeed([3,6,7,11], 8))         # ✅ Output: 4
    print(sol.minEatingSpeed([30,11,23,4,20], 5))    # ✅ Output: 30
    print(sol.minEatingSpeed([30,11,23,4,20], 6))    # ✅ Output: 23
