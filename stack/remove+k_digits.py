class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        # If we must remove all digits
        if len(num) == k:
            return "0"

        stack = []
        for ch in num:
            # remove larger previous digits while we still can
            while k > 0 and stack and stack[-1] > ch:
                stack.pop()
                k -= 1
            stack.append(ch)

        # if removals remain, remove from the end
        if k > 0:
            stack = stack[:-k]

        # strip leading zeros
        i = 0
        while i < len(stack) and stack[i] == '0':
            i += 1
        res = ''.join(stack[i:])

        return res if res else "0"


# quick tests
if __name__ == "__main__":
    sol = Solution()
    print(sol.removeKdigits("1432219", 3))  # "1219"
    print(sol.removeKdigits("10200", 1))    # "200"
    print(sol.removeKdigits("10", 2))       # "0"
    print(sol.removeKdigits("112", 1))      # "11"
    print(sol.removeKdigits("100200", 1))   # "00200" -> "200"
