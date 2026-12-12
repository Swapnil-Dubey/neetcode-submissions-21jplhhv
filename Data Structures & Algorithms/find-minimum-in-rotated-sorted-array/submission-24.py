import math
class Solution:
    def findMin(self, nums: List[int]) -> int:
        #ologn time so binary search


        #search for the pivot (6->1) (its gonna have the minimum element) # other side of the pivot is the fully sorted side


        l = 0
        r = len(nums)-1
        res = math.inf

        while l<=r:
            mid = (l+r)//2
            res = min(res, nums[mid], nums[l])#check nums l too bcz what if the whole array is sorted

            if nums[l]<=nums[mid]: #lhs is sorted: pivot in rhs
                l = mid+1
            else: #rhs is sorted: pivot in lhs
                r = mid-1
        return res
                