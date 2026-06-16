def bellman_ford(edges, n, src):
    # Step 0: initialize distances
    dist = [float('inf')] * n
    dist[src] = 0

    print("Initial distances:", dist)

    # Step 1: relax all edges V-1 times
    for i in range(n - 1):
        print(f"\nPass {i + 1}")
        updated = False

        for u, v, w in edges:
            if dist[u] != float('inf') and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                updated = True
                print(f"  Relaxed edge {u}->{v} ({w}), dist = {dist}")

        if not updated:
            print("  No updates in this pass, stopping early")
            break

    # Step 2: one extra pass to detect negative cycle
    print("\nNegative cycle check pass")
    for u, v, w in edges:
        if dist[u] != float('inf') and dist[u] + w < dist[v]:
            print("  Negative cycle detected!")
            return None

    return dist
edges = [
    (1, 2, 1),
    (2, 3, 1),
    (0, 1, 1),
    (0, 3, 10)

]

n = 4   # nodes: 0,1,2,3
src = 0

result = bellman_ford(edges, n, src)
print("\nFinal shortest distances:", result)


edges = [
    (0, 1, 1),
    (1, 2, -2),
    (2, 1, -2)
]
n = 3   # nodes: 0,1,2,3
src = 0
result = bellman_ford(edges, n, src)
print("\nFinal shortest distances:", result)