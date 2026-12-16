class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        dp = {}
        def dfs(i): #length of longest inc subseq starting at index i
            if i in dp:
                return dp[i]
            if i<0 or i>=len(nums):
                return 0
            if i==len(nums)-1:
                return 1
            res = []  
            for x in range(i+1,len(nums)):
                if nums[x]>nums[i]:
                    res.append(dfs(x))
            if res==[]:
                dp[i] = 1
            else:
                dp[i] = 1+max(res)
            return dp[i]
        results = []
        for i in range(len(nums)):
            results.append(dfs(i))
        return max(results)
