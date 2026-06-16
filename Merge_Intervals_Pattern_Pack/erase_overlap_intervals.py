
from typing import List

def eraseOverlapIntervals(intervals: List[List[int]]) -> int:
    intervals.sort(key=lambda x: x[1])
    count = 0
    prev_end = intervals[0][1]

    for s, e in intervals[1:]:
        if s < prev_end:
            count += 1
        else:
            prev_end = e
    return count
