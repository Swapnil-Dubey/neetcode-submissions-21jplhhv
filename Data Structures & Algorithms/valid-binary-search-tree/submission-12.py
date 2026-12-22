import math
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        

        def helper(root, leftmin, rightmax):
            if root:
                if not leftmin<root.val<rightmax:
                    return False
                else:
                    return helper(root.left, leftmin, root.val) and helper(root.right, root.val, rightmax)
            else:
                return True
        return helper(root, -math.inf, math.inf)