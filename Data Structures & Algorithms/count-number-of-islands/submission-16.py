class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])
        res = 0
        visited = set() # set of visited positions (r,c)



        def visit(r,c):
            if r>=0 and r<ROWS and c>=0 and c<COLS and (r,c) not in visited:
                visited.add((r,c))
                if r+1<ROWS and grid[r+1][c]=='1':
                    visit(r+1,c)
                if r-1<ROWS and grid[r-1][c]=='1':
                    visit(r-1,c)
                if c+1<COLS and grid[r][c+1]=='1':
                    visit(r,c+1)
                if c-1<COLS and grid[r][c-1]=='1':
                    visit(r,c-1)
                
                



    



        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c]=='1' and (r,c) not in visited:#start exploring an island thats not been visited
                    res+=1
                    visit(r,c)
        return res

