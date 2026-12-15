class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:

        dp = {} # memoization : (x,y):sum


        def dfs(x,y):# returns the min sum of numbers to reach x,y from 0,0 on a mxn grid

            if x==len(grid)-1 and y==len(grid[0])-1:
                dp[(x,y)] = grid[x][y]
                return dp[(x,y)]
            if (x,y) in dp:
                return dp[(x,y)]

            if x<0 or x>=len(grid):
                return math.inf         # wanna make sure we are within the grid
            elif y<0 or y>=len(grid[0]):
                return math.inf

            
            
            res1 = dfs(x+1,y)
            res2 = dfs(x,y+1)

            dp[(x,y)] = grid[x][y]+min(res1,res2)

            return dp[(x,y)]
            

        return dfs(0,0)
                
