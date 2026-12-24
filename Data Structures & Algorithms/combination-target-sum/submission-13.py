class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        #arr of distinc tintegers nums
        # target int target
        # unique COMBINATIONS of nums where sum == target
        #same nuimber can be chosen many times


        res = []
        def dfs(i,currsum, currarr):
            if currsum==target:
                res.append(currarr.copy()) ######## append a copy not a reference!!!
                return #### break after finding a match!!!!!
            
            if currsum>target:
                return

            if i<0 or i>=len(nums):
                return
            
            currarr.append(nums[i])
            dfs(i,currsum+nums[i],currarr)
            currarr.pop()
            dfs(i+1,currsum,currarr)

            return res
        return dfs(0,0,[])
            
            