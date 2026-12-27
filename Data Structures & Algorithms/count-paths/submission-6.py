class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = {} ##### DONT FORGET THIS

        # at each step we can make two choices: either go down or go right
        def dfs(x,y): #starting at x,y position, returns the number of possible unique paths that can be taken from (x,y) to grid[m-1][n-1]
            if (x,y) in dp:
                return dp[(x,y)]
            if (x<0 or x>m-1 or y<0 or y>n-1):
                dp[(x,y)] = 0
                return 0
            if (x,y) == (m-1,n-1):
                dp[(x,y)] = 1
                return 1
            dp[(x,y)] = dfs(x+1,y)+dfs(x,y+1) ###### DONT USE NONLOCAL RES here bcz every return would return the updated res +=1. instead use local res for each call.
            return dp[(x,y)]

        return dfs(0,0)