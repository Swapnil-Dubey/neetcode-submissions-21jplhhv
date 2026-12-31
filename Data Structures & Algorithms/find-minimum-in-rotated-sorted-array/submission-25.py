import math
class Solution:
    def findMin(self, nums: List[int]) -> int:
        #find pivot


        l = 0
        r = len(nums)-1
        res = math.inf

        while l<=r:
            mid = (l+r)//2
            res = min(res, nums[l], nums[r], nums[mid])

            if nums[l]<=nums[mid]: #pivot is on the right
                l = mid+1
            else:
                r = mid-1
        return res