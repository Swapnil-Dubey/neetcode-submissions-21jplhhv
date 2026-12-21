# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        
        def helper(root):
            if root == None:
                return None
            else:
                right = root.left
                root.left = root.right
                root.right = right
            helper(root.left)
            helper(root.right)
            return root
        return helper(root)