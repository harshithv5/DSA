"""
Problem: Set Matrix Zeroes
Pattern: Marker optimization (in-place)
"""

def setZeroes(matrix):
    rows, cols = len(matrix), len(matrix[0])
    first_row_zero = any(matrix[0][c] == 0 for c in range(cols))
    first_col_zero = any(matrix[r][0] == 0 for r in range(rows))

    # Use first row & col as markers
    for r in range(1, rows):
        for c in range(1, cols):
            if matrix[r][c] == 0:
                matrix[r][0] = matrix[0][c] = 0

    # Apply markers
    for r in range(1, rows):
        for c in range(1, cols):
            if matrix[r][0] == 0 or matrix[0][c] == 0:
                matrix[r][c] = 0

    if first_row_zero:
        for c in range(cols):
            matrix[0][c] = 0

    if first_col_zero:
        for r in range(rows):
            matrix[r][0] = 0


"""
Dry Run:
Input:
[
 [1,1,1],
 [1,0,1],
 [1,1,1]
]

Markers:
row 1, col 1 marked

Final:
[
 [1,0,1],
 [0,0,0],
 [1,0,1]
]
"""

# Time: O(m*n)
# Space: O(1)
