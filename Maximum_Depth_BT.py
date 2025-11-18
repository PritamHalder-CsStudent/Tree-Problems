# Maximum Depth (Height) of binary tree 

# Approach:

# Height of a binary tree =
# Number of nodes in the longest path from root to leaf.
# Example:

#       1
#      / \
#     2   3
#    /
#   4
#
# The longest path is: 1 → 2 → 4

# Number of nodes = 3

# Let’s compute using recursion:

# At node 4:
# left_height = 0 (no child)
# right_height = 0
# height = 1 + max(0, 0) = 1   <-- leaf node height = 1

#At node 2:
#left_height = 1 (from node 4)
#right_height = 0
#height = 1 + max(1, 0) = 2

#At root node 1:
#left_height = 2
#right_height = 1
#height = 1 + max(2, 1) = 3


# So total height = 3

# why do we add +1 in height calculation?
# Because each node itself contributes 1 level to the height.

# Because when you come back from recursion:
# left_height gives height below current node
#You still need to count the current node itself

#So we add +1.




# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root):
       
        if root==None:  # If the node is None, height = 0.
            return 0

        leftDepth=self.maxDepth(root.left)
        rightDepth=self.maxDepth(root.right)
       
        return  1+max(leftDepth,rightDepth)
        
        

        