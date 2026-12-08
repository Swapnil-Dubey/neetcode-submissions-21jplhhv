class Solution:
    def maxArea(self, heights: List[int]) -> int:
        #start from outermost 2 bars (track the max) and move the smaller height one in (for a chance to find a larger height one inside)

        l = 0
        r = len(heights)-1
        res = 0

        while l<r:
            res = max(res,(r-l)*min(heights[r],heights[l]))

            if heights[r]<heights[l]:
                r-=1
            else:
                l+=1
        return res