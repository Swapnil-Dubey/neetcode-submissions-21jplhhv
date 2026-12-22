# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # lets get in order traversal result of the BST

        inorder = []

        def traverse(root):
            if root:
                traverse(root.left)
                inorder.append(root.val)
                traverse(root.right)
        traverse(root)
        return inorder[k-1]


            #start at root, visit left value


