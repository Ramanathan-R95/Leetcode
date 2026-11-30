class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        n = len(cost)
        if n == 1:
            return cost[0]
        if n == 2:
            return min(cost[0],cost[1])
        dp = [float("inf")]* n
        dp[0] = cost[0]
        dp[1] = cost[1]
        for i in range(2,n):
            dp[i] = min(dp[i - 1] ,dp[i -2] ) + (cost[i] if (i - 1 ) < n   else 0)
        print(dp)
        return min(dp[n-1],dp[n-2])
        