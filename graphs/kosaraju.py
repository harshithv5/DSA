def kosaraju(n, adj):
    visited = [False]*n
    stack = []

    def dfs1(u):
        visited[u] = True
        for v in adj[u]:
            if not visited[v]:
                dfs1(v)
        stack.append(u)

    for i in range(n):
        if not visited[i]:
            dfs1(i)
    print(stack)
    rev_adj = {i: [] for i in range(n)}
    for u in adj:
        for v in adj[u]:
            rev_adj[v].append(u)

    visited = [False]*n
    sccs = []

    def dfs2(u, comp):
        visited[u] = True
        comp.append(u)
        for v in rev_adj[u]:
            if not visited[v]:
                dfs2(v, comp)

    while stack:
        node = stack.pop()
        if not visited[node]:
            comp = []
            dfs2(node, comp)
            print(comp)
            sccs.append(comp)

    return sccs


adj = {
    0: [1],
    1: [2],
    2: [0, 3],
    3: [4],
    4: [3]
}

print(kosaraju(5 , adj))