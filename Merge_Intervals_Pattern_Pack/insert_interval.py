
from typing import List

def insert(intervals: List[List[int]], new: List[int]) -> List[List[int]]:
    intervals.append(new)
    intervals.sort(key=lambda x: x[0])
    res = [intervals[0]]
    for s, e in intervals[1:]:
        last_end = res[-1][1]
        if s <= last_end:
            res[-1][1] = max(last_end, e)
        else:
            res.append([s, e])
    return res
