# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if(root == None):
            return True

        left = self.height(root.left)
        right = self.height(root.right)

        if(abs(left-right) <= 1):
            return self.isBalanced(root.left) and self.isBalanced(root.right)
        
        return False

    def height(self, root: Optional[TreeNode]) -> int:
        if(root == None):
            return 0
        
        return max(self.height(root.left), self.height(root.right)) + 1