"""
Problem: Game of Life
Pattern: In-place state encoding
"""

def gameOfLife(board):
    rows, cols = len(board), len(board[0])

    def neighbors(r, c):
        count = 0
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                if dr == 0 and dc == 0:
                    continue
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols:
                    count += board[nr][nc] & 1
        return count

    # First pass: encode next state
    for r in range(rows):
        for c in range(cols):
            live = neighbors(r, c)
            if board[r][c] == 1 and live in (2, 3):
                board[r][c] |= 2
            if board[r][c] == 0 and live == 3:
                board[r][c] |= 2

    # Second pass: shift
    for r in range(rows):
        for c in range(cols):
            board[r][c] >>= 1


"""
Dry Run:
Use bit encoding:
0 -> 00
1 -> 01
Next live -> set bit 2 (10)
"""

# Time: O(m*n)
# Space: O(1)
