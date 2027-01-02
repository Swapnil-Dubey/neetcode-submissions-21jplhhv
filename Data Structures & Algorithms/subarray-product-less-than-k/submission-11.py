class Solution:
    def numSubarrayProductLessThanK(self, nums: List[int], k: int) -> int:
        l = 0
        r = 0
        res = 0
        currproduct = 1


        while r<len(nums):
            currproduct*=nums[r]

            while l<=r and currproduct>=k:
                currproduct//=nums[l]
                l+=1
            res+=r-l+1
            r+=1
        return res
