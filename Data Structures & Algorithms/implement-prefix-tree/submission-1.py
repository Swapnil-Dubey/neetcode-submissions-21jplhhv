class Node:
    def __init__(self, children = {}, is_end = False):
        self.is_end = is_end
        self.children = {} #hashmap child char:nodepointer

class PrefixTree:

    def __init__(self):
        self.root = Node()
        

    def insert(self, word: str) -> None:
        curr = self.root

        for c in range(len(word)):
            if word[c] not in curr.children:
                curr.children[word[c]] = Node()
            if c == len(word)-1:
                curr.children[word[c]].is_end = True
                
            curr = curr.children[word[c]]
                



    def search(self, word: str) -> bool:
        curr = self.root
        for c in word:
            if c in curr.children:
                curr = curr.children[c]
            else:
                return False
        return curr.is_end
        


    def startsWith(self, prefix: str) -> bool: #this function is why we are implementing a trie, otherwise a hashmap is enough
        curr = self.root
        for c in prefix:
            if c in curr.children:
                curr = curr.children[c]
            else:
                return False
        return True
                
        

        
        