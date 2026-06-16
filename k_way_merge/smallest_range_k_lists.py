
import heapq
from typing import List

def smallestRange(nums: List[List[int]]) -> List[int]:
    heap = []
    curr_max = float('-inf')

    for r in range(len(nums)):
        heapq.heappush(heap, (nums[r][0], r, 0))
        curr_max = max(curr_max, nums[r][0])

    best_start, best_end = float('-inf'), float('inf')

    while True:
        curr_min, r, idx = heapq.heappop(heap)

        if curr_max - curr_min < best_end - best_start:
            best_start, best_end = curr_min, curr_max

        if idx + 1 == len(nums[r]):
            break

        nxt = nums[r][idx + 1]
        heapq.heappush(heap, (nxt, r, idx + 1))
        curr_max = max(curr_max, nxt)

    return [best_start, best_end]
