# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.maxHeight = 0
        def dfs(root: TreeNode) -> int:
            if not root:
                return 0

            leftHeight = dfs(root.left) 
            rightHeight = dfs(root.right)

            self.maxHeight = max(self.maxHeight,leftHeight+rightHeight)
            
            return 1 + max(leftHeight, rightHeight)
        
        ans = dfs(root)
        return self.maxHeight