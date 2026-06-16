from collections import defaultdict
from typing import List

class Solution:
    def findRepeatedDnaSequences(self, s: str) -> List[str]:
        """
        Find all 10-letter-long DNA sequences that occur more than once in a DNA string.
        """

        seen = defaultdict(int)   # stores how many times each substring has appeared
        result = set()            # use set to avoid duplicates
        currstr = ""              # sliding window string
        left = 0                  # left pointer for the window

        for right in range(len(s)):
            # expand the window by adding current character
            currstr += s[right]

            # shrink window if size > 10
            if right - left + 1 > 10:
                currstr = currstr[1:]  # remove leftmost char
                left += 1

            # when window size == 10
            if right - left + 1 == 10:
                seen[currstr] += 1
                # add to result only when it's the 2nd occurrence
                if seen[currstr] == 2:
                    result.add(currstr)

        return list(result)


# ------------------ DRIVER CODE ------------------
if __name__ == "__main__":
    sol = Solution()

    # Example 1
    s1 = "AAAAACCCCCAAAAACCCCCCAAAAAGGGTTT"
    print("Input:", s1)
    print("Output:", sol.findRepeatedDnaSequences(s1))
    # Expected: ["AAAAACCCCC", "CCCCCAAAAA"]

    print()

    # Example 2
    s2 = "AAAAAAAAAAAAA"
    print("Input:", s2)
    print
