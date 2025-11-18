# Right view of the BST 


#Approach:
# Here we take a list data structure , that helps to print right view of tree . if level of tree == length of list 
# then we add this to list as answer 


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def right_Bt(self,node,level,ans_list):
        if node==None:
            return 
        if level==len(ans_list):
            ans_list.append(node.val)
        self.right_Bt(node.right,level+1,ans_list) # right side call of the tree
        self.right_Bt(node.left,level+1,ans_list)  # left side call of the 

    def rightSideView(self, root):
        level=0
        ans_list=[]
        self.right_Bt(root,level,ans_list)
        return ans_list
        