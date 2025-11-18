# Boundary elements of a tree 

# Given a root of a Binary Tree, return its boundary traversal in the following order:

# Left Boundary: Nodes from the root to the leftmost non-leaf node, preferring the left child over the right and excluding leaves.

# Leaf Nodes: All leaf nodes from left to right, covering every leaf in the tree.

# Reverse Right Boundary: Nodes from the root to the rightmost non-leaf node, 
# preferring the right child over the left, excluding leaves, and added in reverse order.

# Approach:



'''
class Node:
    def __init__(self, val):
        self.data = val
        self.right = None
        self.left = None
'''

class Solution:
    
    def is_leaf(self, node):
        return node is not None and node.left is None and node.right is None  # check the leaf node or not

    def left_boundary(self, node, res):  # left boundary elements of tree
        while node:
            if not self.is_leaf(node): # if node is not a leaf node then add the result array
                res.append(node.data)
            if node.left:
                node = node.left
            else:
                node = node.right


    def right_boundary(self, node, res):
        temp = []
        while node:
            if not self.is_leaf(node):
                temp.append(node.data)
            if node.right:
                node = node.right
            else:
                node = node.left
        # add in reverse for correct boundary order
        res.extend(temp[::-1])


    def collect_leaf(self, node, res):
        if node is None:
            return
        if self.is_leaf(node):
            res.append(node.data)
            return
        self.collect_leaf(node.left, res)
        self.collect_leaf(node.right, res)


    def boundaryTraversal(self, root):
        res = []
        if root is None:
            return res

        # root (only if not leaf)
        if not self.is_leaf(root):
            res.append(root.data)

        # left boundary (excluding root & leaves)
        self.left_boundary(root.left, res)

        # all leaf nodes
        self.collect_leaf(root, res)

        # right boundary (excluding root & leaves)
        self.right_boundary(root.right, res)

        return res

