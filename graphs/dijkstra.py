import heapq

def dijkstra(adj, src):
    dist = {node: float('inf') for node in adj}
    dist[src] = 0
    heap = [(0, src)]   # (distance, node)
    while heap:
        curr_dist, u = heapq.heappop(heap)

        # Ignore outdated entries
        if curr_dist > dist[u]:
            continue

        for v, w in adj[u]:
            new_dist = curr_dist + w
            if new_dist < dist[v]:
                dist[v] = new_dist
                heapq.heappush(heap, (new_dist, v))

    return dist
adj = {
    0: [(1, 2), (2, 5)],
    1: [(3, 3)],
    2: [(3, 1)],
    3: []
}
print(dijkstra(adj, 0))
