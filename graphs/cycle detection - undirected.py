visited = set()
adj_undirected = {
    0: [1, 2],
    1: [0, 3],
    2: [0, 3],
    3: [1, 2]
}

def dfs(u, parent):
    visited.add(u)
    print(f"Enter {u}, parent = {parent}, visited = {visited}")

    for v in adj_undirected[u]:
        print(f"  At {u}, checking neighbor {v}")

        if v not in visited:
            if dfs(v, u):
                return True

        elif v != parent:
            print(f"  Cycle detected at edge {u} - {v}")
            return True

    print(f"Exit {u}")
    return False


print(dfs(0 , -1))
