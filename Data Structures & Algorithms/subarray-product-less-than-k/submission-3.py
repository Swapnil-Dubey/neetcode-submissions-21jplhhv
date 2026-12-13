class Solution:
    def numSubarrayProductLessThanK(self, nums: List[int], k: int) -> int:
        #number of subarrays in a window = size of window

        l = 0
        r = 0
        currproduct = nums[0]
        res = 0

        if k<=1:
            return 0

        while r<len(nums):
            if currproduct<k:
                res+=(r-l+1)
                r+=1
                if r<len(nums):
                    currproduct*=nums[r]
            else:
                currproduct/=nums[l]
                l+=1
        return res
            
