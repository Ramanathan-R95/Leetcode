class Solution:
    def uniquePathsWithObstacles(self, grid: list[list[int]]) -> int:
        if grid[0][0] == 1:
            return 0
        m = len(grid)
        n = len(grid[0])
        dp = [[0] * n for i in range(m)]
        dp[0][0] = 1
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    dp[i][j] = 0
                else:
                    if i - 1 > -1:
                        dp[i][j] += dp[i - 1 ][j]
                    if j -1 > -1:
                        dp[i][j] += dp[i][j -1]
        return dp[m-1][n-1]
        