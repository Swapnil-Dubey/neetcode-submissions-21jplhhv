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


# Didn't advance curr after creating a node in insert, so new letters piled up under the same node instead of forming a chain.

# Set is_end only on new nodes, so inserting "apple" then "app" never marked "app" as a word.

# Checked self.root.children instead of curr.children in search and startsWith, so you never moved down the tree.

# Wrote curr[c] instead of curr.children[c], treating the node as if it were its dictionary.

# Forgot curr = self.root in startsWith.
                
        

        
        