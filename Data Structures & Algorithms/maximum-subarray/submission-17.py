import math
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        #l and r pointers,
        #maintain a currwindowsum, as soon as currwindow sum turns negative, move l to r+1 and r = l
        # maintain max sum res


        l = 0
        r = 0
        currwindowsum = 0
        res = -math.inf

        while r<len(nums):
            currwindowsum+=nums[r]
            res = max(res, currwindowsum)

            if currwindowsum<0:
                if r!=len(nums)-1:
                    l = r+1
                    r = l
                    currwindowsum = 0
                else:
                    return res
            else:
                r+=1
        return res





            