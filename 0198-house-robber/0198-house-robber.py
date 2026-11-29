class Solution:
    def rob(self, nums: list[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]
        if n == 2:
            return max(nums[0],nums[1])
        dp = [0] * (n + 1)
        dp[0] = nums[0]
        for i in range(1,n):
            
            dp[i] = max(dp[i - 1], (dp[i - 2] if i - 2 > -1 else 0) + nums[i])
        return dp[n -1]
                