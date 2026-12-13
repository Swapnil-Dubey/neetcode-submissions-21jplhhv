class Node:
    def __init__(self, key = None, val = None, prev = None, next = None):
        self.key = key
        self.val = val
        self.prev = prev
        self.next = next



class LRUCache:

    #trick: hashmap where value is the pointer to the node that stores key:value, left and right
    #           LRU and MRU pointers

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.lru = Node()
        self.mru = Node()

        self.hashmap = {} # key to pointer

        self.lru.next = self.mru
        self.mru.prev = self.lru

        
    def remove(self, key: int) -> Node:
        if key in self.hashmap:
            nodetoberemoved = self.hashmap[key]
            prev = nodetoberemoved.prev
            next = nodetoberemoved.next
            if prev:
                prev.next = next
            if next:
                next.prev = prev
            return nodetoberemoved


    def get(self, key: int) -> int:
        if key in self.hashmap:
            node = self.remove(key)

            #insert in nthe rightmost psn
            prev = self.mru.prev
            next = self.mru
            if node:
                node.prev = prev
            if prev:
                prev.next = node

            if node:
                node.next = next
            if next:
                next.prev = node
            
            
            return self.hashmap[key].val
        

        return -1
        

    def put(self, key: int, value: int) -> None:
        if key in self.hashmap:
            node = self.hashmap[key]
            self.remove(key)
            node.val = value
            prev = self.mru.prev
            next = self.mru

            node.prev = prev
            if prev:
                prev.next = node

            node.next = next
            next.prev = node

        else:
            self.hashmap[key] = Node(key,value,None,None)

            node = self.hashmap[key]

            prev = self.mru.prev
            next = self.mru

            node.prev = prev
            if prev:
                prev.next = node

            node.next = next
            next.prev = node


            if len(self.hashmap)>self.capacity:
                removed = self.remove(self.lru.next.key)

                del self.hashmap[removed.key]

        
