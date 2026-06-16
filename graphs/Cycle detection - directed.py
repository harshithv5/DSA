def has_cycle_directed(adj):
    visited = set()
    in_stack = set()

    def dfs(u):
        visited.add(u)
        in_stack.add(u)

        for v in adj[u]:
            if v not in visited:
                if dfs(v):           # child says "cycle"
                    return True      # bubble up
            elif v in in_stack:      # back-edge to active path
                return True

        in_stack.remove(u)           # leaving this path
        return False                 # no cycle found below

    for node in adj:
        if node not in visited:
            if dfs(node):
                return True

    return False

adj = {
    0: [1],
    1: [2],
    2: [1]
}

print(has_cycle_directed(adj))  # True
