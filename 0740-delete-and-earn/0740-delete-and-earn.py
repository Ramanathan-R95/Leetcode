class Solution:
    def deleteAndEarn(self, nums: list[int]) -> int:
        
        
        d = {}
      
        for i in nums:
           
            if i in d:
                d[i] += 1
            else:
                d[i] = 1
        nums = list(set(nums))
        nums.sort()
        if len(nums) == 1:
            return nums[0] * d[nums[0]]
        sl = nums[0] * d[nums[0]]
        l = max(sl,nums[1]*d[nums[1]]) if nums[1] - 1 == nums[0] else sl + nums[1] *d[nums[1]]
        if len(nums) == 2:
            return l
        for i in range(2,len(nums)):
            temp = nums[i] * d[nums[i]]
            if nums[i] -  1 == nums[i -1]:
                temp = max(temp + sl , l)
            else:
                temp += l 
            sl = l
            l = temp
        return max(sl,l)


        