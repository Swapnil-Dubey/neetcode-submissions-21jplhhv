class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        visited = set()

        ROWS = len(grid)
        COLS = len(grid[0])

        def visit(r,c):
            if (r,c) not in visited:
                visited.add((r,c))

                if r+1 in range(ROWS) and grid[r+1][c] == '1':
                    visit(r+1,c)
                if r-1 in range(ROWS) and grid[r-1][c] == '1':
                    visit(r-1,c)
                if c+1 in range(COLS) and grid[r][c+1] == '1':
                    visit(r,c+1)
                if c-1 in range(COLS) and grid[r][c-1] == '1':
                    visit(r,c-1)


        res = 0

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == '1' and (r,c) not in visited:
                    res+=1
                    visit(r,c)
        return res
        