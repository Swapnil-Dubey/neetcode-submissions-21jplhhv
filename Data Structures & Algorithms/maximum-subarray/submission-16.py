class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        l = 0
        r = 0
        ressofar = nums[0]


        #r just moved -> if our current array in scope sum is negative start a new arr a r+1 otherwise continue the array

        currsum = 0

        while r<len(nums):
            currsum+=nums[r]
            ressofar = max(ressofar,currsum)

            if currsum<0:
                if r!=len(nums)-1:
                    currsum = 0
                

                    l = r+1
           
            r+=1
        return ressofar





        