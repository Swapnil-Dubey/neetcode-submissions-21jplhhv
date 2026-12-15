class Solution:
    def numSubarrayProductLessThanK(self, nums: List[int], k: int) -> int:
        #number of distinct possible subarrays in window of size k = k(k+1)/2

        l = 0
        r = 0
        currproduct = 1
        res = 0
        
        while r<len(nums):
            currproduct*=nums[r]

            while l<=r and currproduct>=k:
                currproduct/=nums[l]
                l+=1
            #now the range l ->r sits where all subarrays are products<=k
            res+=(r-l+1)

            r+=1
        return res

