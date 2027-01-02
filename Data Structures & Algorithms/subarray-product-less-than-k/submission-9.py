class Solution:
    def numSubarrayProductLessThanK(self, nums: List[int], k: int) -> int:
        #input = int [] nums, int k
        #output: int res: number of contig subarryas where product of all elements in subarray is strictly<k
        #base case example 1, edge case(no subarrays) example 0
        #approach: sliding window, keep increasing window until product<=k, if it >k then reduce window by l+=1
        #O(n)

        l = 0
        r = 0
        currproduct = 1
        res =0 


        while r<len(nums):
            currproduct*=nums[r]

            if currproduct<k:
                res+=r-l+1
                r+=1
            else:
                while l<=r and currproduct>=k:
                    currproduct//=nums[l]
                    l+=1
                res+=r-l+1
                r+=1
        return res
