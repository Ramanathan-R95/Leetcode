class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        n = len(matrix)
        dp = [[float("inf")] * (n + 2) for _ in range(n + 1)]
        for i in range(n+2):
            dp[n][i] = 0
        for i in range(n -1 , -1,-1 ):
            for j in range(n):
                dp[i][j] = matrix[i][j] + min(dp[i+1][j-1],dp[i+1][j],dp[i+1][j+1])
        
        return min(dp[0])

        