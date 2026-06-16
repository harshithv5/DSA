from collections import Counter, defaultdict


class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t:
            return ""

        need = Counter(t)  # required counts
        window = defaultdict(int)  # current counts

        have, need_count = 0, len(need)  # how many chars currently match requirement
        res, res_len = [-1, -1], float("inf")

        left = 0
        # Step 2: Expand right pointer
        for right in range(len(s)):
            c = s[right]
            window[c] += 1



            # If char frequency matches required frequency
            if c in need and window[c] == need[c]:
                have += 1

            # Step 3: Shrink from left if valid
            while have == need_count:
                # Update result if smaller window found
                if (right - left + 1) < res_len:
                    res = [left, right]
                    res_len = right - left + 1
                # Remove left char from window
                window[s[left]] -= 1
                if s[left] in need and window[s[left]] < need[s[left]]:
                    have -= 1
                left += 1
        l, r = res
        return s[l:r + 1] if res_len != float("inf") else ""


# ----------------------------
# Test Cases
# ----------------------------
if __name__ == "__main__":
    sol = Solution()

    # Example 1
    print(sol.minWindow("ADOBECODEBANC", "ABC"))  # Expected: "BANC"

    # Example 2
    print(sol.minWindow("a", "a"))  # Expected: "a"

    # Example 3
    print(sol.minWindow("a", "aa"))  # Expected: ""
