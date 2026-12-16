class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        dp = {0:0,1:0}
        def dfs(i): #returns the min cost to reach ith index
            if i in dp:
                return dp[i]
            
            dp[i] = min(cost[i-2]+dfs(i-2),cost[i-1]+dfs(i-1))
            return dp[i] 



        return dfs(len(cost))