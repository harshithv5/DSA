import math

def minSpeedOnTime(dist, hour):
    n = len(dist)

    # 🚫 Quick impossible case
    if hour <= n - 1:
        return -1

    # ✅ Helper function: check if we can reach on time with a given speed
    def canReach(speed):
        total_time = 0
        for i in range(n - 1):
            total_time += math.ceil(dist[i] / speed)  # wait for integer hour
        total_time += dist[-1] / speed  # last train exact time
        return total_time <= hour

    # 🧭 Binary search for minimum valid speed
    left, right = 1, 10**7

    while left < right:
        mid = (left + right) // 2
        if canReach(mid):
            right = mid  # try smaller speed
        else:
            left = mid + 1  # need faster speed

    # 🏁 Verify and return result
    return left if canReach(left) else -1


# ------------------------------
# 🧪 Example Tests
# ------------------------------

print(minSpeedOnTime([1, 3, 2], 6))      # ✅ Output: 1
print(minSpeedOnTime([1, 3, 2], 2.7))    # ✅ Output: 3
print(minSpeedOnTime([1, 3, 2], 1.5))    # ❌ Output: -1
print(minSpeedOnTime([1, 1, 100000], 2.01))  # ✅ O
