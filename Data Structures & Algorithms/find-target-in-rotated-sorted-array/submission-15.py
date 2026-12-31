class Solution:
    def search(self, nums: List[int], target: int) -> int:
        #other sid eof pivot is sorted, if its not in the sorted range, then search the side of pivot

        l = 0
        r = len(nums)-1

        while l<=r:
            mid = (l+r)//2

            if nums[mid] == target:
                return mid
            elif nums[l]<=nums[mid] and nums[l]<=target<=nums[mid]:
                r = mid-1
            elif nums[l]<=nums[mid] and not nums[l]<=target<=nums[mid]:
                l = mid+1
            elif nums[mid]<=nums[r] and nums[mid]<=target<=nums[r]:
                l = mid+1
            else:
                r = mid-1
            
        return -1
            