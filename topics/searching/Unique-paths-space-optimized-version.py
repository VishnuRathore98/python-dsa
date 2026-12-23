def unique_paths_optimized(m, n):
    row = [1] * n
    for _ in range(1, m):
        for j in range(1, n):
            row[j] += row[j - 1]   # row[j] is "from above", row[j-1] is "from left"
    return row[-1]

print(unique_paths_optimized(3, 7))   # 28