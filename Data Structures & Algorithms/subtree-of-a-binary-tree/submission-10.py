# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        #input:
        #output
        #constraints
        # normal cases and run through
        # edge cases and run through
        #brute force and time complexity
        #optimal approach and time complexity


        def helper(root, subRoot):
            if not subRoot and not root:
                return True
            if root and subRoot:
                if root.val == subRoot.val:
                    return helper(root.left, subRoot.left) and helper(root.right, subRoot.right)
            if not root:
                return False
            if not subRoot:
                return False
            

        res = helper(root,subRoot)
        if res:
            return True
        if root:
            return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)
        else:
            return False
        
