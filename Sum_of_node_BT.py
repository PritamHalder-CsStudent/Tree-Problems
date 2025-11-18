# Given a binary tree, find the sum of values of all the nodes. 
# Input: root = [10, 20, 30, 40, 60, N, N]
#           10
#         /   \
#        20    30
#      /    \
#    40     60

#Output: 160
#Explanation: The sum of all the nodes is 10 + 20 + 30 + 40 + 60.
# Approach:
# using preoder traversal method we go to every node and sum the value of node
# With the help of global variable 'total' we store the sum of all nodes in a BT

class Solution:
    def solve(self,node):
        global total
        if node==None: # base case 
            return 
        total+=node.data # total calculation 
        self.solve(node.left) # go to left subtree
        self.solve(node.right) # go to right subtree
        
    def sumBT(self, root):
        global total
        total=0
        self.solve(root)
        return total