from typing import List


class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:

        def canShip(capacity):
            day_used = 1
            current_load = 0

            for w in weights:
                if current_load + w > capacity:
                    day_used += 1
                    current_load = 0
                current_load += w

            return day_used <= days

        left = max(weights)
        right = sum(weights)

        while left < right:
            mid = (left + right) // 2

            if canShip(mid):
                right = mid
            else:
                left = mid + 1

        return left


# ----------------------------
# 🧪 Example Test Runs
# ----------------------------
if __name__ == "__main__":
    sol = Solution()
    print(sol.shipWithinDays([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5))  # ✅ Output: 15
    print(sol.shipWithinDays([3, 2, 2, 4, 1, 4], 3))  # ✅ Output: 6
    print(sol.shipWithinDays([1, 2, 3, 1, 1], 4))  # ✅ Output: 3
