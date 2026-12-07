class Solution {
    public int minimumTotal(List<List<Integer>> triangle) {
        int n = triangle.size();
        int[] dp = new int[triangle.get(n - 1).size()];
        int prev = triangle.get(n - 1).size();
        for (int i = n -1; i >=0; i--){
            for(int j = 0; j < triangle.get(i).size(); j++){
                int temp = triangle.get(i).get(j);
                if(j + 1 < prev)
                    dp[j] = temp + Math.min(dp[j],dp[j + 1]);
                else
                    dp[j] += temp;
                 
            }
            prev = triangle.get(i).size();
        }
        return dp[0];        


        
    }
}