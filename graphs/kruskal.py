class DSU:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False

        if self.rank[rx] < self.rank[ry]:
            self.parent[rx] = ry
        elif self.rank[rx] > self.rank[ry]:
            self.parent[ry] = rx
        else:
            self.parent[ry] = rx
            self.rank[rx] += 1

        return True


def kruskal(n, edges):
    dsu = DSU(n)
    edges.sort(key=lambda x: x[2])

    mst = []
    cost = 0

    for u, v, w in edges:
        if dsu.union(u, v):
            mst.append((u, v, w))
            cost += w
            if len(mst) == n - 1:
                break

    return mst, cost
edges = [
    (0, 1, 1),
    (2, 3, 2),
    (0, 2, 3),
    (1, 3, 4),
    (0, 3, 5)
]

mst, cost = kruskal(4, edges)
print(mst)
print(cost)
