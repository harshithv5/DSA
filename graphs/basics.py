"""
GRAPH REPRESENTATIONS – ALL VARIANTS IN ONE FILE
Author: ---
Purpose: Learn graph construction fundamentals
"""

from collections import defaultdict
INF = float('inf')

# --------------------------------------------------
# 1. UNDIRECTED, UNWEIGHTED — ADJACENCY LIST
# --------------------------------------------------

def build_undirected_unweighted_adj_list(n, edges):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    return adj


# Example
n = 4
edges = [(0, 1), (0, 2), (1, 3), (2, 3)]
adj_list_uu = build_undirected_unweighted_adj_list(n, edges)
print("here")
print(adj_list_uu)


# --------------------------------------------------
# 2. DIRECTED, UNWEIGHTED — ADJACENCY LIST
# --------------------------------------------------

def build_directed_unweighted_adj_list(n, edges):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
    return adj


# Example
edges = [(0, 1), (0, 2), (1, 3)]
adj_list_du = build_directed_unweighted_adj_list(n, edges)
# print(adj_list_du)


# --------------------------------------------------
# 3. UNDIRECTED, WEIGHTED — ADJACENCY LIST
# --------------------------------------------------

def build_undirected_weighted_adj_list(n, edges):
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))
    return adj


# Example
edges = [(0, 1, 4), (0, 2, 7), (1, 3, 2), (2, 3, 3)]
adj_list_uw = build_undirected_weighted_adj_list(n, edges)
# print(adj_list_uw)


# --------------------------------------------------
# 4. DIRECTED, WEIGHTED — ADJACENCY LIST
# --------------------------------------------------

def build_directed_weighted_adj_list(n, edges):
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        adj[u].append((v, w))
    return adj


# Example
edges = [(0, 1, 4), (0, 2, 7), (1, 3, 2)]
adj_list_dw = build_directed_weighted_adj_list(n, edges)
# print(adj_list_dw)


# --------------------------------------------------
# 5. UNDIRECTED, UNWEIGHTED — ADJACENCY MATRIX
# --------------------------------------------------

def build_undirected_unweighted_adj_matrix(n, edges):
    matrix = [[0]*n for _ in range(n)]
    for u, v in edges:
        matrix[u][v] = 1
        matrix[v][u] = 1
    return matrix


# Example
# adj_matrix_uu = build_undirected_unweighted_adj_matrix(n, edges)
# print(adj_matrix_uu)


# --------------------------------------------------
# 6. DIRECTED, UNWEIGHTED — ADJACENCY MATRIX
# --------------------------------------------------

def build_directed_unweighted_adj_matrix(n, edges):
    matrix = [[0]*n for _ in range(n)]
    for u, v in edges:
        matrix[u][v] = 1
    return matrix


# --------------------------------------------------
# 7. UNDIRECTED, WEIGHTED — ADJACENCY MATRIX
# --------------------------------------------------

def build_undirected_weighted_adj_matrix(n, edges):
    matrix = [[INF]*n for _ in range(n)]
    for i in range(n):
        matrix[i][i] = 0
    for u, v, w in edges:
        matrix[u][v] = w
        matrix[v][u] = w
    return matrix


# --------------------------------------------------
# 8. DIRECTED, WEIGHTED — ADJACENCY MATRIX
# --------------------------------------------------

def build_directed_weighted_adj_matrix(n, edges):
    matrix = [[INF]*n for _ in range(n)]
    for i in range(n):
        matrix[i][i] = 0
    for u, v, w in edges:
        matrix[u][v] = w
    return matrix


# --------------------------------------------------
# 9. CONVERT ADJACENCY LIST → ADJACENCY MATRIX
#    (UNWEIGHTED)
# --------------------------------------------------

def adj_list_to_adj_matrix_unweighted(adj):
    n = len(adj)
    matrix = [[0]*n for _ in range(n)]
    for u in range(n):
        for v in adj[u]:
            matrix[u][v] = 1
    return matrix


# --------------------------------------------------
# 10. CONVERT ADJACENCY LIST → ADJACENCY MATRIX
#     (WEIGHTED)
# --------------------------------------------------

def adj_list_to_adj_matrix_weighted(adj):
    n = len(adj)
    matrix = [[INF]*n for _ in range(n)]
    for i in range(n):
        matrix[i][i] = 0
    for u in range(n):
        for v, w in adj[u]:
            matrix[u][v] = w
    return matrix

def arbitarty_nodes(nodes , edges):
    index = {node: i for i, node in enumerate(nodes)}
    n = len(nodes)
    print(index)
    matrix = [[0] * n for _ in range(n)]

    for u, v in edges:
        i, j = index[u], index[v]
        matrix[i][j] = 1
        matrix[j][i] = 1
nodes = [2, 3, 6]
edges = [(2, 3), (3, 6)]
arbitarty_nodes(nodes , edges)
# --------------------------------------------------
# END OF FILE
# --------------------------------------------------
