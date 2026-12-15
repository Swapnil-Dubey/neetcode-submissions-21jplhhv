class Node:
    def __init__(self, key = 0, value = 0, left = None, right = None):
        self.key = key
        self.value = value
        self.left = left
        self.right = right



class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        # we want o(1) value lookup so hashset

        self.hashset = {}

        #remove the LRU so instead of key:value we do key:node (node stores key, value, left, right)
        #and we also declare LRU pointer and MRU pointer

        self.lru = Node()
        self.mru = Node()
        self.lru.right = self.mru
        self.mru.left = self.lru
        

    def get(self, key: int) -> int:
        if key in self.hashset:
            removednode = self.remove(key)
            leftofmru = self.mru.left
            self.mru.left = removednode
            removednode.right = self.mru
            leftofmru.right = removednode
            removednode.left = leftofmru
            return self.hashset[key].value
        return -1

        
    def remove(self,key:int)->Node:
        if key in self.hashset:
            nodetoberemoved = self.hashset[key]
            left = nodetoberemoved.left
            right = nodetoberemoved.right
            left.right = right
            right.left = left
            return nodetoberemoved
        return None

        

    def put(self, key: int, value: int) -> None:
        if key in self.hashset:
            removednode = self.remove(key)
            leftofmru = self.mru.left
            self.mru.left = removednode
            removednode.right = self.mru
            leftofmru.right = removednode
            removednode.left = leftofmru
            removednode.value = value
        else:
            self.hashset[key] = Node(key, value)
            removednode = self.hashset[key]
            leftofmru = self.mru.left
            self.mru.left = removednode
            removednode.right = self.mru
            leftofmru.right = removednode
            removednode.left = leftofmru

            if len(self.hashset)>self.capacity:
                removednode= self.remove(self.lru.right.key)
                del self.hashset[removednode.key]
            
        return None

        
