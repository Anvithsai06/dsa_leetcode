# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        a=[]
        def inorder(root,a):
            if root is None:
                return
            inorder(root.left,a)
            if a and a[-1]==root.val:
                a.append("False")
            else:
                a.append(root.val)
            inorder(root.right,a)
        inorder(root,a)
        if "False" in a:
            return False
        return a==sorted(a)
