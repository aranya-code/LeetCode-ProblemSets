from collections import deque

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        
        level_size = 0
        level_result =[]
        
        if root is None:
            return level_result
        
        queue = deque()
        queue.append(root)

        while len(queue)>0:

            level_size =len(queue)
            level = []

            for i in range(level_size):

                curr = queue.popleft()        
                # print(curr.val, end=' ')
                level.append(curr.val)
            
                if curr.left is not None:
                    queue.append(curr.left)

                if curr.right is not None:
                    queue.append(curr.right)
            
            level_result.append(level)



        return level_result
        
