# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # dfs, have to exhaust every node probably
        # dfs should be a height calculation but also track a BEST diameter which is the height of left + height of right


        diam = 0
        def height(root):
            nonlocal diam
            if not root: return 0
            l, r = height(root.left), height(root.right)
            diam = max(diam, l+r)
            return 1 + max(l, r)
        
        height(root)
        return diam