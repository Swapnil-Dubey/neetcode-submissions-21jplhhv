class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        seen = {} #index:LIS


        def dfs(i): #returns length of longest Increasing subseq starting at index i
            if i in seen:
                return seen[i]
            if i!=len(nums)-1:
                ress = []
                for j in range(i+1,len(nums)):
                    if nums[j]>nums[i]:
                        ress.append(dfs(j))
                if ress == []:
                    return 1
                seen[i] = 1+max(ress)
            

            if i not in seen:
                return 1
            else: return seen[i]

        res = []
        for i in range(len(nums)):
            res.append(dfs(i))

        return max(res)


            