def valid_tree(n, edges):
    if len(edges) != n - 1:
        return False   # wrong edge count -> can't be a tree

    parent = list(range(n))

    def find(x):
        if parent[x] != x:
            parent[x] = find(parent[x])   # path compression
        return parent[x]

    for a, b in edges:
        root_a, root_b = find(a), find(b)
        if root_a == root_b:
            return False   # already connected -> cycle
        parent[root_b] = root_a

    return True


print(valid_tree(5, [[0, 1], [0, 2], [0, 3], [1, 4]]))   # True
print(valid_tree(5, [[0, 1], [1, 2], [2, 3], [1, 3], [1, 4]]))   # False (cycle, 5 edges)
print(valid_tree(4, [[0, 1], [2, 3]]))   # False (disconnected, only 2 edges)
