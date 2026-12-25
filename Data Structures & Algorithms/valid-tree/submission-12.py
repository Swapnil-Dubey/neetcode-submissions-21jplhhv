class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # with union find we can detect cycles as well as count connected components
        # if connected components>1 then not a tree, if a cycle then not a tree

        PARENT = [i for i in range(n)]
        RANK = [1]*n

        def parent(n):
            while n!=PARENT[n]:
                PARENT[n] = PARENT[PARENT[n]]
                n = PARENT[n]
            return n

        def union(n1,n2):
            parent_n1 = parent(n1)
            parent_n2 = parent(n2)
            if parent_n1!=parent_n2:
                if RANK[parent_n1]>RANK[parent_n2]:
                    PARENT[parent_n2] = parent_n1
                    RANK[parent_n1]+=RANK[parent_n2]
                else:
                    PARENT[parent_n1] = parent_n2
                    RANK[parent_n2]+=RANK[parent_n1]
            else:
                return False
            return True
        

        for (n1, n2) in edges:
            res = union(n1,n2)
            if res == False:
                return False
        unique_parents = set()
        for i in range(n):
            unique_parents.add(parent(i))
        return len(unique_parents)==1



                