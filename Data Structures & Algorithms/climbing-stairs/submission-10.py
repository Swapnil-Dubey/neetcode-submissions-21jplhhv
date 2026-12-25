class Solution:
    def climbStairs(self, n: int) -> int:
        

        dp = {0:1}

        def f(n): # returns number of distinct ways to reach nth floor
            if n<0:
                return 0
            if n in dp:
                return dp[n]
            
            res = f(n-1)+f(n-2)

            dp[n] = res
            return dp[n]
        return f(n)
        