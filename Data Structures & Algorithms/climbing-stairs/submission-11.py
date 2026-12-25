class Solution:
    def climbStairs(self, n: int) -> int:
        

        dp = {0:1}

        def f(i): # returns number of distinct ways to reach ith floor
            if i<0:
                return 0
            if i in dp:
                return dp[i]
            
            res = f(i-1)+f(i-2)

            dp[i] = res
            return dp[i]
        return f(n)
        