def topo_sort_dfs(adj):
    visited = set()
    in_stack = set()   # for cycle detection
    order = []

    def dfs(u):
        visited.add(u)
        in_stack.add(u)

        for v in adj[u]:
            if v not in visited:
                if dfs(v):
                    return True
            elif v in in_stack:
                return True   # cycle detected

        in_stack.remove(u)
        order.append(u)       # POSTORDER
        return False

    for node in adj:
        if node not in visited:
            if dfs(node):
                raise ValueError("Cycle detected: topo sort not possible")

    return order[::-1]        # reverse postorder
adj = {
    5: [0, 2],
    0: [4],
    2: [3],
    3: [1],
    1: [],
    4: []
}

print(topo_sort_dfs(adj))
