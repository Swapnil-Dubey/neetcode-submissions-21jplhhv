"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        oldtonew = {}


        #create graph structure with dfs (leaving neighbors mapped to old nodes empty)


        def dfs(node):
            # creates graphs sturcture in oldtonew
            if node:
                newnode = Node(node.val)
                oldtonew[node] = newnode

                for oldneighbor in node.neighbors:
                    if oldneighbor in oldtonew:
                        newneighbor = oldtonew[oldneighbor]
                        newnode.neighbors.append(newneighbor)
                    else:
                        newneighbor = dfs(oldneighbor)
                        newnode.neighbors.append(newneighbor)
                        oldtonew[oldneighbor] = newneighbor
                

                return newnode

        return dfs(node)