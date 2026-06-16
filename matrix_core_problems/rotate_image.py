"""
Problem: Rotate Image (90 degrees clockwise)
Pattern: Matrix transformation (in-place)
"""

def rotate(matrix):
    n = len(matrix)

    # Step 1: Transpose (swap rows with columns)
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

    # Step 2: Reverse each row
    for row in matrix:
        row.reverse()


"""
Dry Run:
Input:
[
 [1,2,3],
 [4,5,6],
 [7,8,9]
]

After transpose:
[
 [1,4,7],
 [2,5,8],
 [3,6,9]
]

After reversing rows:
[
 [7,4,1],
 [8,5,2],
 [9,6,3]
]
"""

# Time: O(n^2)
# Space: O(1)
