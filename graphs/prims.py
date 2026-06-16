import heapq

def prim(n, adj):
    visited = [False] * n
    heap = [(0, 0)]  # (weight, node)
    total_cost = 0
    edges_used = 0

    while heap and edges_used < n:
        w, u = heapq.heappop(heap)
        if visited[u]:
            continue

        visited[u] = True
        total_cost += w
        edges_used += 1

        for v, wt in adj[u]:
            if not visited[v]:
                heapq.heappush(heap, (wt, v))

    return total_cost
adj = {
    0: [(1,1), (2,3), (3,5)],
    1: [(0,1), (3,4)],
    2: [(0,3), (3,2)],
    3: [(0,5), (1,4), (2,2)]
}

print(prim(4, adj))
