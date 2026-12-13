class Solution:
    def search(self, nums: List[int], target: int) -> int:

        #search for the pivot, the other side is fully sorted
        #   remember to handle l and r and mid separately

        l = 0   
        r = len(nums)-1

        while l<=r:
            mid = (l+r)//2

            if nums[mid]==target:
                return mid
            if nums[l]<=nums[mid]: # lhs is sorted
                if nums[l]<=target<=nums[mid]:
                    r = mid-1
                else:
                    l = mid+1
            elif nums[mid]<=nums[r]: #rhs is sorted
                if nums[mid]<=target<=nums[r]:
                    l = mid+1
                else:
                    r = mid-1
        return -1
        