# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
        tree_list = []
        
        def helper(node):

            if node is None:
                return 

            helper(node.left)
            tree_list.append(node.val)
            helper(node.right)

        helper(root)
        

        return tree_list

        
        