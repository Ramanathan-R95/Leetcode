class Solution:
    def help(self,nums,s,e):
        sl = nums[s]
        l = max(nums[s + 1],nums[s])
        for i in range(s+2,e + 1):
            temp = max(sl + nums[i], l) 
            sl = l
            l = temp
        return max(sl,l)

    def rob(self, nums: list[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]
        if n == 2:
            return max(nums[0],nums[1])
        return max(self.help(nums,0,n-2),self.help(nums,1,n-1))
        