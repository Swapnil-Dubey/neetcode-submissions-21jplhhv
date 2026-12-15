class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = {} #memoization repeated work
        def dfs(amt): # returns the fewest number of coins needed to make amt

            if amt in dp:
                return dp[amt]

            if amt<0:
                dp[amt] = -1
                return dp[amt]
            elif amt==0:
                dp[amt] = 0
                return dp[amt]
            
            res = []
            for coin in coins:
                recres = dfs(amt-coin)
                if recres>=0:
                    res.append(recres)
            
            if res == []:
                dp[amt] = -1
                return dp[amt]
            dp[amt] = 1+min(res)
            return dp[amt]
        return dfs(amount)