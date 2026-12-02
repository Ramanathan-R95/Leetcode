class Solution:
    
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        ml = 0
        for i in wordDict:
            ml = max(ml,len(i))
        words = set(wordDict)
        dp = [-1] * len(s)
        
        def help(n,i):
            if i >= n:
                return True
            if dp[i] != -1:
                return dp[i]
            
            res = False
            for j in range(i,n):
                if j - i + 1 > ml:
                    break
                if s[i:j + 1] in words:
                    res = (res or help(n,j+1) )
            dp[i] = res
            return res
        return help(len(s),0)
        
                


        