class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        # lets make 2 sets - one set of all the cells water can reach from pacific ocean 2) atlantic ocean
        #since the question wants water to flow from cell to ocean. lets start at the bordering cells and search for cells that are height > current cell.



        ROWS = len(heights)
        COLS = len(heights[0])
        visitedpacific = set()
        visitedatlantic = set() 

        # O(ROWSXCOLS)


        def dfs(r,c,visited):
            if r>=0 and r<=ROWS-1 and c>=0 and c<=COLS-1 and (r,c) not in visited:
                visited.add((r,c))
                if r+1>=0 and r+1<=ROWS-1 and heights[r+1][c]>=heights[r][c] and (r+1,c) not in visited:

                    dfs(r+1,c,visited)
                    

                if r-1>=0 and r-1<=ROWS-1 and heights[r-1][c]>=heights[r][c] and (r-1,c) not in visited:

                    dfs(r-1,c,visited)

                if c+1>=0 and c+1<=COLS-1 and heights[r][c+1]>=heights[r][c] and (r,c+1) not in visited:

                    dfs(r,c+1,visited)

                if c-1>=0 and c-1<=COLS-1 and heights[r][c-1]>=heights[r][c] and (r,c-1) not in visited:

                    dfs(r,c-1,visited)



        for r in range(ROWS):
            dfs(r,0,visitedpacific)

            dfs(r,COLS-1,visitedatlantic)



        for c in range(COLS):
            dfs(0,c,visitedpacific)

            dfs(ROWS-1,c,visitedatlantic)


        res = list()

        for (r,c) in visitedpacific:
            if (r,c) in visitedatlantic:
                res.append([r,c])
        return res

        

