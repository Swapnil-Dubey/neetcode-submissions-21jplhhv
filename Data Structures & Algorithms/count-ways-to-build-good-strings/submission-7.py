import sys
sys.setrecursionlimit(200000)

class Solution:
    def countGoodStrings(self, low: int, high: int, zero: int, one: int) -> int:
        dp = {}
        def dfs(length): # returns number of possbile strings with this length
            if length in dp:
                return dp[length]
            if length>high:
                dp[length] = 0
                return dp[length]
            if length>=low:
                dp[length] = 1+dfs(length+zero)+dfs(length+one)
                return dp[length]
            dp[length] = dfs(length+zero)+dfs(length+one)
            return dp[length]

        return dfs(0)%1000000007

            