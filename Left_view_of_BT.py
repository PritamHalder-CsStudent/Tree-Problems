# Given the root of a binary tree. 
# Your task is to return the left view of the binary tree. 
# The left view of a binary tree is the set of nodes visible when the tree is viewed from the left side.


# Input: root = [1, 2, 3, N, N, 4, N, N, 5, N, N]

# Output: [1, 2, 4, 5]
# Explanation: From the left side of the tree, only the nodes 1, 2, 4, and 5 are visible.


#Approach:
# Modification of preorder traversal...


''' 
class Node:

    def __init__(self, val):
        self.data = val
        self.right = None
        self.left = None 
'''

class Solution:
    def  print_leftview(self,node,level,ans_list):
        if node ==None:
            return 
        if level==len(ans_list): # when ans_lisit size is equal to level of the tree then we add node at ans_list
            ans_list.append(node.data)
        self.print_leftview(node.left,level+1,ans_list)   # call for left side of the node 
        self.print_leftview(node.right,level+1,ans_list)  # call for right side of the node 

        
    def leftView(self, root):
        level=0
        ans_list=[]  # here we create a ans_list to store left side of the tree 
        self.print_leftview(root,level,ans_list) 
        return ans_list
    
    
        
