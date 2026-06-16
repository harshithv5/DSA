class Solution:
    def canBeValid(self, s: str, locked: str) -> bool:
        if len(s) % 2 == 1:
            return False

        open_v = 0
        for i in range(len(s)):
            if s[i] == '(' or locked[i] == '0':
                open_v += 1
            else:
                open_v -= 1
            if open_v < 0:
                return False

        close_v = 0
        for i in range(len(s) - 1, -1, -1):
            if s[i] == ')' or locked[i] == '0':
                close_v += 1
            else:
                close_v -= 1
            if close_v < 0:
                return False

        return True


# ✅ Example test cases
if __name__ == "__main__":
    sol = Solution()
    tests = [
        ("))()))", "111111"),
        ("))()))", "010100"),
        ("()", "11"),
        ("())(", "1001"),
        ("())(", "1111"),
    ]

    for s, locked in tests:
        print(f"s = {s}, locked = {locked} → {sol.canBeValid(s, locked)}")
