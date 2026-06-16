
from typing import List
import heapq

def findKthLargest(nums: List[int], k: int) -> int:
    heap = []
    for n in nums:
        heapq.heappush(heap, n)
        if len(heap) > k:
            heapq.heappop(heap)
    return heapq.heappop(heap)
