class Solution:
    def canJump(self, nums: List[int]) -> bool:
        #last index is the goal
        #start always at index 0

        goal = len(nums)-1

        #instead of building from ground up lets build from top down and run loop over all the positions from top to bottom and shift the goal towrds 0 as we go 

        for i in range(len(nums)-2,-1,-1):
            if nums[i]+i>=goal:
                goal = i
        return goal == 0