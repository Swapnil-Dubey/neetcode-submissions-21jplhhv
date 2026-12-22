# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        #bfs is the level order traversal
        if not root:
            return []
        queue = deque() #fifo
        queue.append(root)

        res = []

        while queue:
            curr = []
            for i in range(len(queue)): #layer by layer
                first = queue.popleft()
                if first.left:
                    queue.append(first.left)
                if first.right:
                    queue.append(first.right)
                curr.append(first.val)
            res.append(curr)
        return res