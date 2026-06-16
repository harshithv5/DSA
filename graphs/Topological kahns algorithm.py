from collections import defaultdict, deque

def topo_kahn(adj):
    indeg = defaultdict(int)

    for u in adj:
        indeg[u] += 0
        for v in adj[u]:
            indeg[v] += 1

    q = deque([u for u in indeg if indeg[u] == 0])
    order = []

    while q:
        u = q.popleft()
        order.append(u)

        for v in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)

    if len(order) != len(indeg):
        raise ValueError("Cycle detected: topo sort not possible")

    return order
adj = {
    'A': ['C'],
    'B': ['C'],
    'C': ['D'],
    'D': []
}

print(topo_kahn(adj))
