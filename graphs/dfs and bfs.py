from collections import deque

def bfs(start, adj):
    visited = set()
    q = deque([start])
    visited.add(start)

    while q:
        node = q.popleft()
        print(node, end=" ")

        for nei in adj[node]:
            if nei not in visited:
                visited.add(nei)
                q.append(nei)



def dfs(node, adj, visited):
    visited.add(node)
    print(node, end=" ")

    for nei in adj[node]:
        if nei not in visited:
            dfs(nei, adj, visited)
adj = {
    0: [1, 2],
    1: [0, 3],
    2: [0, 3],
    3: [1, 2]
}

visited = set()
bfs(0, adj)
# dfs(0, adj, visited)