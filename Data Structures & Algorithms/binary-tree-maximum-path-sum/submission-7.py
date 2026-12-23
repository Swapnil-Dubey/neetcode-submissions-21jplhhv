# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        res = root.val
        # we can only split once at one node in a path

        #brute: for every single node consider it being the root node and then for left side and right side calc rcursively whats the max path sum we could create.

        #optimal at each node calc the max path sum we can get if : 1)are allowed to split 2) are not allowed to split





        def dfs(root):
            nonlocal res

            if not root:
                return 0

            leftmax = dfs(root.left)
            leftmax = max(leftmax,0)
            rightmax = dfs(root.right)
            rightmax = max(rightmax,0)

            #compute max path sum with split

            maxpathsumsplit = root.val+leftmax+rightmax
            res = max(res,maxpathsumsplit)

            return root.val+max(leftmax, rightmax)
        dfs(root)
        return res



        

