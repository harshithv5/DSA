from collections import deque

def bfs_shortest_path(adj, src):
    visited = set([src])
    distance = {src: 0}

    q = deque([src])

    while q:
        u = q.popleft()

        for v in adj[u]:
            if v not in visited:
                visited.add(v)
                distance[v] = distance[u] + 1
                q.append(v)

    return distance


adj = {
    0: [1, 2],
    1: [0, 3],
    2: [0],
    3: [1]
}

print(bfs_shortest_path(adj, 0))
