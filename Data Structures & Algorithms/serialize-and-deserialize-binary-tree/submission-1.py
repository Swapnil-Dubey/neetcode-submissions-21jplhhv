# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        #preorder traversal
        traversal = []

        def dfs(root):
            if not root:
                traversal.append('N') 
                return
            traversal.append(str(root.val))
            dfs(root.left)
            dfs(root.right)

            return
        dfs(root)

        res = ','.join(traversal)
        return res

        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        strlist = data.split(',')

        i = 0

        def dfs():
            nonlocal i
            if strlist[i] == 'N':
                i+=1
                return None
            
            node = TreeNode(int(strlist[i]))
            i+=1
            node.left = dfs()
            node.right = dfs()

            return node

        root = dfs()
        return root



