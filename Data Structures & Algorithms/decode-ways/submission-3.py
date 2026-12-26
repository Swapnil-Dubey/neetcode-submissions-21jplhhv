class Solution:
    def numDecodings(self, s: str) -> int:
        dp = {}

        def dfs(i): #starting at ith position, how many ways to decode the string until end of s
            if i == len(s):
                return 1
            if i>len(s) or s[i] == '0':
                return 0
            if i in dp:
                return dp[i]
            
            #take either just this digit
            res = dfs(i+1)

            #if taking two digits make sure if its starts with 2, its max 26

            if i<len(s)-1 and s[i]=='2' and s[i+1] in '0123456': #####
                res+=dfs(i+2)
            elif s[i]=='1':
                res+=dfs(i+2)
            dp[i] = res
            return dp[i]
        return dfs(0)