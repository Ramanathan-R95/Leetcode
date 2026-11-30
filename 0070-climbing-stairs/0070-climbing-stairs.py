class Solution:
    def climbStairs(self, n: int) -> int:
        if n == 1:
            return n
        sl = 1
        l = 1
        for i in range(2,n+1):
            temp = sl + l
            sl = l
            l = temp
        return l