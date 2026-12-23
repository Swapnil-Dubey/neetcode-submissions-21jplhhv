class Node:
    def __init__(self):
        self.is_end = False
        self.children = {} #hashmap child char:nodepointer

    def addWord(self, word):
        curr = self
        for c in word:
            if c not in curr.children:
                curr.children[c] = Node()
            curr = curr.children[c]
        curr.is_end = True



class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = Node()
        for w in words:
            root.addWord(w)


        ROWS, COLS = len(board), len(board[0])


        res, visit = set(), set()

        def dfs(r,c,node,word):
            if (r<0 or r == ROWS or c<0 or c== COLS or (r,c) in visit or board[r][c] not in node.children):
                return 
            visit.add((r,c))
            node = node.children[board[r][c]]
            word+=board[r][c]

            if node.is_end:
                res.add(word)
                                  
            dfs(r+1,c, node, word)
            dfs(r-1,c, node, word)
            dfs(r,c+1, node, word)
            dfs(r,c-1, node, word)

            visit.remove((r,c))

        for r in range(ROWS):
            for c in range(COLS):
                dfs(r,c,root,"")

        return list(res)
        