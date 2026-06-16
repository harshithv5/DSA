import heapq


class Solution:
    def nthUglyNumber(self, n: int) -> int:
        heap = [1]
        seen = set([1])
        primes = [2, 3, 5]

        ugly = 1  # will hold the popped value

        for _ in range(n):
            ugly = heapq.heappop(heap)

            for p in primes:
                new_val = ugly * p

                if new_val not in seen:
                    seen.add(new_val)
                    heapq.heappush(heap, new_val)

        return ugly
