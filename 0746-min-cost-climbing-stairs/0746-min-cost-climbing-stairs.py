class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        n = len(cost)
        if n == 1:
            return cost[0]
        if n == 2:
            return min(cost[0],cost[1])
        sl = cost[0]
        l = cost[1]
        for i in range(2,n):
            temp = min(sl ,l ) + cost[i]
            sl = l
            l = temp
        
        return min(sl,l)
        