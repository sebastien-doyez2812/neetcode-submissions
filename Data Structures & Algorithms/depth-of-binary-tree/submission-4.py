# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        distance = 0
        if not root:
            return distance
        
        distance_left = 1 + self.maxDepth(root.left)
        distance_right =  1 + self.maxDepth(root.right)
 
        return max(distance_right, distance_left)



        