class Solution {
    public int rob(int[] nums) {
        int n = nums.length;
        if(n == 1)
            return nums[0];
        if(n == 2)
            return Math.max(nums[0],nums[1]);
        int sl = nums[0];
        int l = Math.max(nums[0],nums[1]);
        int temp;
        for(int i = 2; i < n; i++ ){
            temp = Math.max(sl + nums[i],l);
            sl = l;
            l = temp;


        }
        return l;
        
    }
}