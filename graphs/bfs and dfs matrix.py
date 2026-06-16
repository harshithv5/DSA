# DFS traversal on a matrix
# Visits all connected 1s starting from a given cell

def dfs_matrix(grid, start_r, start_c):
    rows, cols = len(grid), len(grid[0])
    visited = set()
    result = []

    def dfs(r, c):
        if r < 0 or c < 0 or r >= rows or c >= cols:
            return
        if grid[r][c] == 0 or (r, c) in visited:
            return

        visited.add((r, c))
        result.append((r, c))
        dfs(r + 1, c)
        dfs(r - 1, c)
        dfs(r, c + 1)
        dfs(r, c - 1)

    dfs(start_r, start_c)
    return result


# --------- EXECUTION ---------
grid = [
    [1, 1, 0],
    [0, 1, 0],
    [1, 0, 1]
]

print("DFS traversal starting at (0,0):")
print(dfs_matrix(grid, 0, 0))


# BFS traversal on a matrix
# Visits all connected 1s starting from a given cell

from collections import deque

def bfs_matrix(grid, start_r, start_c):
    rows, cols = len(grid), len(grid[0])
    visited = set()
    result = []

    queue = deque([(start_r, start_c)])
    visited.add((start_r, start_c))

    while queue:
        r, c = queue.popleft()
        result.append((r, c))

        for dr, dc in [(1,0), (-1,0), (0,1), (0,-1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                if grid[nr][nc] == 1 and (nr, nc) not in visited:
                    visited.add((nr, nc))
                    queue.append((nr, nc))

    return result


# --------- EXECUTION ---------
grid = [
    [1, 1, 0],
    [0, 1, 0],
    [1, 0, 1]
]

print("BFS traversal starting at (0,0):")
print(bfs_matrix(grid, 0, 0))
