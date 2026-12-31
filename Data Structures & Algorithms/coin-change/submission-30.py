class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = {}
        def dfs(amount): # returns the min number of coins needed to make amount
            results = []
            if amount == 0:
                return 0
            if amount<0:
                dp[amount] = -1
                return dp[amount]
            if amount in dp:
                return dp[amount]
            for coin in coins:
                res = dfs(amount-coin)
                if res == -1:
                    continue
                else:
                    results.append(res)

            if not results:
                dp[amount] = -1
                return dp[amount]
            
            dp[amount] = min(results) +1
            return dp[amount]
        return dfs(amount)
            