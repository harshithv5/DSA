
import heapq
from typing import List

def kthSmallest(matrix: List[List[int]], k: int) -> int:
    n = len(matrix)
    heap = []
    for r in range(n):
        heapq.heappush(heap, (matrix[r][0], r, 0))

    for _ in range(k - 1):
        val, r, c = heapq.heappop(heap)
        if c + 1 < len(matrix[r]):
            heapq.heappush(heap, (matrix[r][c+1], r, c+1))

    return heapq.heappop(heap)[0]
