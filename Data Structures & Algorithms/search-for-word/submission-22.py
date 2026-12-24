class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS = len(board)
        COLS = len(board[0])




        def search(x,y,currstr,nextcharindex): #dfs search - returns bool 
            if nextcharindex>=len(word): #found the full word 
                return True

            if x>=0 and x<len(board) and y>=0 and y<len(board[0]) and (x,y) not in visited: ####bound checks >=0
                if board[x][y] == word[nextcharindex]:
                    visited.add((x,y))
                    res = search(x+1,y,currstr+word[nextcharindex],nextcharindex+1) or search(x-1,y,currstr+word[nextcharindex],nextcharindex+1) or search(x,y+1,currstr+word[nextcharindex],nextcharindex+1) or search(x,y-1,currstr+word[nextcharindex],nextcharindex+1) ##########dont throw the result away
                    visited.remove((x,y))#############

                    return res
                


        for r in range(ROWS):
            for c in range(COLS):
                visited = set()
                if board[r][c]==word[0]:
                    res = search(r,c,"",0)
                    if res == True:
                        return True
        return False

        