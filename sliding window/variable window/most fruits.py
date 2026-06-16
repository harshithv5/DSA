from collections import defaultdict
from typing import List

class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        left = 0
        seen = defaultdict(int)
        maxlen = 0

        for right in range(len(fruits)):
            seen[fruits[right]] += 1

            while len(seen) > 2:
                seen[fruits[left]] -= 1
                if seen[fruits[left]] == 0:
                    del seen[fruits[left]]
                left += 1

            maxlen = max(maxlen, right - left + 1)

        return maxlen
print(Solution().totalFruit([1,2,1]))          # 3
print(Solution().totalFruit([0,1,2,2]))        # 3
print(Solution().totalFruit([1,2,3,2,2]))      # 4
print(Solution().totalFruit([3,3,3,1,2,1,1,2,3,3,4]))  # 5


s = ['floewewew' , 'fleew']
s1 = sorted(s , key = len)
print(s1)
