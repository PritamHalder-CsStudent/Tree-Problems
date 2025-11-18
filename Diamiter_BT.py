# Diamiter of a Binary tree 

# The diameter of a binary tree is the length of the longest path between any two nodes in a tree. 
# This path may or may not pass through the root.

# The length of a path between two nodes is represented by the number of edges between them.

# Approach:
# using height calculation we can solve it 

class Solution:
  
    def solve(self,root):
        global maxdiameter
        if root==None:
            return 0

        # height calculation of left and right subtree
        lHeight=self.solve(root.left)
        rHeight=self.solve(root.right)
        maxdiameter=max(maxdiameter,lHeight+rHeight)

        # return height of current subtree
        return 1+max(lHeight,rHeight)  

    def diameterOfBinaryTree(self, root):
        global maxdiameter    # maxdiameter declear as global because  
        # the code is trying to share one variable across all recursive calls of solve() so that every time a new diameter is computed, 
        # it updates the same global variable.
        maxdiameter=0
        self.solve(root)
        return maxdiameter
        