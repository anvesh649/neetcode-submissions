# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def check(root):
            if not root:
                return True
            if not root.left and not root.right:
                return True

            left = root.left
            right = root.right

            return left.val<=root.val<=right.val and check(left) and check(right)
        

        return check(root)
