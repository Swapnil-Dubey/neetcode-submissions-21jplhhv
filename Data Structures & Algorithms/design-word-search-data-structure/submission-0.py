class Node:
    def __init__(self):
        self.children = {}#char:Node
        self.is_end = False


class WordDictionary:

    def __init__(self):
        self.root = Node()
        

    def addWord(self, word: str) -> None:
        curr = self.root
        for c in range(len(word)):
            if word[c] in curr.children:
                curr = curr.children[word[c]]
            else:
                curr.children[word[c]] = Node()
                curr = curr.children[word[c]]
        
        curr.is_end = True
        

    def search(self, word: str) -> bool:

        def dfs(j, root):
            curr = root
            for c in range(j, len(word)):
                if word[c] == '.':
                    for child in curr.children.values():
                        if dfs(c+1,child):
                            return True

                if word[c] in curr.children:
                    curr = curr.children[word[c]]
                else:
                    return False
            return curr.is_end
        return dfs(0,self.root)

        
