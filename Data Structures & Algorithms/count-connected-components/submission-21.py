class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        #union find
        #   2 arrays: parent storing each node in the input, rank storing how many nodes includign itsself are pointing to it.

        PARENT = [i for i in range(n)] #each starts off as a parent of its own
        RANK = [1]*n

        




        def parent(n):
            while n!=PARENT[n]:
                PARENT[n] = PARENT[PARENT[n]]
                n = PARENT[n]
            return n
                
        

        def union(n1, n2):
            parent_n1 = parent(n1)
            parent_n2 = parent(n2)

            if parent_n1 != parent_n2:
                if RANK[parent_n1]>RANK[parent_n2]:
                    PARENT[parent_n2] = parent_n1
                    RANK[parent_n1]+=RANK[parent_n2]
                else:
                    PARENT[parent_n1] = parent_n2
                    RANK[parent_n2]+=RANK[parent_n1]



        for (n1,n2) in edges:
            #n1 is parent of n2
            union(n1,n2)
        
        uniqueparents = set()
        for i in range(n):
            uniqueparents.add(parent(i))

        return len(uniqueparents)
