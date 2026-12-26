class Solution:
    def rob(self, nums: List[int]) -> int:
        dp = {}
        # at each house we have two choices, either pick the ith and jump to i+2th house or we can choose i+1th and jump to i+3th house

        def dfs(i, result): #retuns maxmimum price so far without getting caught upto and including ith index in nums   
            if (i,result) in dp:
                return dp[(i,result)]
            if i<0:
                dp[(i,result)] = result
                return result
            ith = nums[i]

            res1 = dfs(i-2, result+nums[i])
            res2 = dfs(i-1, result)

            if res1>res2:
                dp[(i,result)] = res1
                return res1
            else:
                dp[(i,result)] = res2
                return res2
        
        return dfs(len(nums)-1,0)