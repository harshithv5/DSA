from typing import List

class Solution:
    def getSubarrayBeauty(self, nums: List[int], k: int, x: int) -> List[int]:
        n = len(nums)
        res = []
        window = []

        for i in range(n):
            window.append(nums[i])

            # remove old element once window exceeds size
            if len(window) > k:
                window.pop(0)

            # process when window is ready
            if len(window) == k:
                sorted_window = sorted(window)
                beauty = sorted_window[x - 1]
                res.append(beauty if beauty < 0 else 0)

        return res


# Example run
print(Solution().getSubarrayBeauty(nums=[1, -1, -3, -2, 3], k=3, x=2))
# Output: [-1, -2, -2]


#optmizied
class Solution:
    def getSubarrayBeauty(self, nums: List[int], k: int, x: int) -> List[int]:
        OFFSET = 50   # shift numbers from [-50…50] to [0…100]
        freq = [0] * 101
        res = []

        left = 0
        for right in range(len(nums)):
            # add new number
            freq[nums[right] + OFFSET] += 1

            # remove old number if window too big
            if right - left + 1 > k:
                freq[nums[left] + OFFSET] -= 1
                left += 1

            # process window when ready
            if right - left + 1 == k:
                count = 0
                beauty = 0
                for v in range(101):  # scan from -50 to 50
                    count += freq[v]
                    if count >= x:   # found x-th smallest
                        beauty = v - OFFSET
                        break
                res.append(beauty if beauty < 0 else 0)

        return res


# Example run
print(Solution().getSubarrayBeauty(nums=[1, -1, -3, -2, 3], k=3, x=2))
# Output: [-1, -2, -2]