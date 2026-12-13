def find_redundant_connection(edges):
    n = len(edges)
    parent = list(range(n + 1))   # nodes are 1..n, so index 0 is unused

    def find(x):
        if parent[x] != x:
            parent[x] = find(parent[x])   # path compression
        return parent[x]

    for a, b in edges:
        root_a, root_b = find(a), find(b)
        if root_a == root_b:
            return [a, b]         # already connected -> this edge makes a cycle
        parent[root_b] = root_a   # merge the two groups

    return []


print(find_redundant_connection([[1, 2], [1, 3], [2, 3]]))             # [2, 3]
print(find_redundant_connection([[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]]))   # [1, 4]
