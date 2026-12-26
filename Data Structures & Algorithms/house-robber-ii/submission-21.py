class Solution:
    def rob(self, nums: List[int]) -> int:
        #starting from bottom up we can either start from the first house (and end up skipping the last house)
        #   or we can start from the second house and end at the last house
        # also at each position we can choose to either include it and skip to i-2th position or skip it and include the i-1th location



        dp = {}

        def dfs(i,result, startedat): #returns the max possible money so far if we end at ith location
            if (i,result, startedat) in dp:
                return dp[(i,result, startedat)]
            if i<0:
                dp[(i,result, startedat)] = result
                return result

            if len(nums)-1==0 and i==0:
                dp[(i,result, startedat)] = nums[0]
                return nums[0]

            if startedat == len(nums)-1 and i==0:
                dp[(i,result, startedat)] = result
                return result

            
            res1 = dfs(i-2, result+nums[i], startedat)
            res2 = dfs(i-1, result, startedat)

            if res1>res2:
                dp[(i,result, startedat)] = res1
                return res1
            else:
                dp[(i,result, startedat)] = res2
                return res2

            




        res1 = dfs(len(nums)-1,0,len(nums)-1) 
        res2 = dfs(len(nums)-2,0,len(nums)-2)###

        return max(res1,res2)
