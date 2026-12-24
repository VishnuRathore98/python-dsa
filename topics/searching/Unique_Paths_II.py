def unique_paths_obstacles(grid):
    m, n = len(grid), len(grid[0])

    if grid[0][0] == 1 or grid[m - 1][n - 1] == 1:
        return 0   # start or end is blocked

    dp = [[0] * n for _ in range(m)]
    dp[0][0] = 1

    for i in range(m):
        for j in range(n):
            if grid[i][j] == 1:
                dp[i][j] = 0   # blocked, no paths through here
                continue
            if i > 0:
                dp[i][j] += dp[i - 1][j]   # from above
            if j > 0:
                dp[i][j] += dp[i][j - 1]   # from left

    return dp[m - 1][n - 1]


grid = [
    [0, 0, 0],
    [0, 1, 0],
    [0, 0, 0]
]
print(unique_paths_obstacles(grid))   # 2