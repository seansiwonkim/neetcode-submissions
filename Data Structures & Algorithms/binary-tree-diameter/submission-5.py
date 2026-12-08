# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        if(root == None):
            return 0
        leftLong = self.dfs(root.left)
        rightLong = self.dfs(root.right)


        return max(leftLong + rightLong, max(self.diameterOfBinaryTree(root.left), self.diameterOfBinaryTree(root.right)))
        

    def dfs(self, root: Optional[TreeNode]) -> int:
        if(root == None):
            return 0

        return max(self.dfs(root.left), self.dfs(root.right)) + 1
        