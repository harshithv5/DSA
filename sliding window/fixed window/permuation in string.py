from collections import Counter

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        window = len(s1)
        left = 0
        currstr = ''
        s1_count = Counter(s1)
        print(f"s1_count = {s1_count}")

        for right in range(len(s2)):
            currstr += s2[right]
            print(f"\nAdded {s2[right]} → currstr = {currstr}")

            # shrink if window size exceeded
            if right - left + 1 > window:
                print(f"Window too big (> {window}), removing {currstr[0]}")
                currstr = currstr[1:]
                left += 1
                print(f"After shrinking: currstr = {currstr}")

            # check when window size == target
            if right - left + 1 == window:
                currcounter = Counter(currstr)
                print(f"Checking window: {currstr}, Counter = {currcounter}")
                if s1_count == currcounter:
                    print("✅ Found permutation!")
                    return True

        print("❌ No permutation found")
        return False


# Example runs
sol = Solution()
print("\n--- Example 1 ---")
print(sol.checkInclusion("ab", "eidbaooo"))  # True

print("\n--- Example 2 ---")
print(sol.checkInclusion("adc", "dcda"))     # True
