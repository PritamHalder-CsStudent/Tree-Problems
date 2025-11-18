# check the Binary tree is BST or not 

#[Approach - 1] Using Specified range of Min and Max Values:

#The idea is to validate a Binary Search Tree (BST) by maintaining a valid range (−∞, +∞) for every node.
# Initially, the root node can hold any value within this full range.
#As we traverse the tree, we narrow the range for each subtree:

# For the left subtree, the upper bound becomes the current node’s value (since all left nodes must be smaller).
# For the right subtree, the lower bound becomes the current node’s value (since all right nodes must be larger).
# If every node’s value falls within its respective valid range,
# the tree satisfies the BST property and is therefore considered a valid BST.


'''
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
'''

class Solution:
    def check_BST(self,node,minlimit,maxlimit):
        if node==None:
            return True
            
        if node.data < minlimit or node.data>maxlimit:
            return False
            
        return self.check_BST(node.left,minlimit,node.data-1) and self.check_BST(node.right,node.data+1,maxlimit)
        
    def isBST(self, root):
        return self.check_BST(root,float('-inf'),float('inf'))
       