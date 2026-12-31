class Node:
    def __init__(self):
        self.key = -1
        self.val = -1
        self.left = None
        self.right = None

class LRUCache:
    #DLL approach with hashmap (key is int value is node of the DLL)

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.lru = Node()
        self.mru = Node()

        self.lru.right = self.mru
        self.mru.left = self.lru

        self.hashmap = dict()
        

    def get(self, key: int) -> int:
        if key in self.hashmap:
            node = self.hashmap[key]
            node.left.right = node.right
            node.right.left = node.left

            node.left = self.mru.left
            self.mru.left.right=node
            node.right = self.mru
            self.mru.left = node

            return self.hashmap[key].val
        else:
            return -1
        

        

    def put(self, key: int, value: int) -> None: #remember max capacity
        if key in self.hashmap:
            self.hashmap[key].val = value

            node = self.hashmap[key]
            node.left.right = node.right
            node.right.left = node.left

            node.left = self.mru.left
            self.mru.left.right=node
            node.right = self.mru
            self.mru.left = node

        else:
            self.hashmap[key] = Node()
            self.hashmap[key].val = value
            self.hashmap[key].key = key

            self.hashmap[key].right = self.mru
            self.hashmap[key].left = self.mru.left
            self.mru.left.right = self.hashmap[key]
            self.mru.left = self.hashmap[key]


            if len(self.hashmap)>self.capacity:
                test_curr = self.lru



                nodetoberemoved = self.hashmap[self.lru.right.key]
                del self.hashmap[self.lru.right.key]

                self.lru.right = nodetoberemoved.right
                nodetoberemoved.right.left = self.lru

                del nodetoberemoved
        return None


        
