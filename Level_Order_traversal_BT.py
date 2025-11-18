# Level order traversal 
# Example Tree

# Let’s assume this binary tree:

#        1
#      /   \
#     2     3
#    / \
#   4   5


#So the nodes level-wise are:
# Level 0 → [1]
#Level 1 → [2, 3]
# Level 2 → [4, 5]

# Call: levelOrder(root)

# res = []

# Call the helper:

# lorderRec(1, 0, res)

# Dry Run Step-by-Step
#  1. At Node = 1, level = 0
# res = []
# len(res) = 0 <= level(0)  → append new list
# res = [ [] ]


# Add node 1:

# res = [ [1] ]


# Recurse left:

# lorderRec(2, 1, res)

# 2. At Node = 2, level = 1
# res = [[1]]
# len(res) = 1 <= level(1) → append new list
# res = [[1], []]


# Add 2:

# res = [[1], [2]]


# Recurse left:

# lorderRec(4, 2, res)

# 3. At Node = 4, level = 2
# res = [[1], [2]]
# len(res) = 2 <= level(2) → append
# res = [[1], [2], []]


# Add 4:

# res = [[1], [2], [4]]


# Recurse left/right of 4 (both None) → return

# Back to node 2, go right child:

# lorderRec(5, 2, res)

# 4. At Node = 5, level = 2
# res = [[1], [2], [4]]
# len(res) = 3 > level(2) → no append


# Add 5:

# res = [[1], [2], [4, 5]]


# Left/right null → return

# Back to node 1, now go right child:

# lorderRec(3, 1, res)

# 5. At Node = 3, level = 1
# res = [[1], [2], [4,5]]
# len(res) = 3 > level(1) → no append


# Add 3:

# res = [[1], [2, 3], [4, 5]]


# Recurse left/right (both null)


# Final res:
'''[
  [1],
  [2, 3],
  [4, 5]
]'''


class Solution:
    def lorderRec(self,node,level,res):
        if node==None:
            return 
        if len(res)<=level:
            res.append([])
        
        res[level].append(node.val)

        if node.left:
            self.lorderRec(node.left,level+1,res)
        if node.right:
            self.lorderRec(node.right,level+1,res)

    def levelOrder(self, root):
        res=[]
        level=0
        self.lorderRec(root,level,res)
        return res


# using queue
# Iterative method to perform level order traversal
def levelOrder(root):
    if root is None:
        return []

    # Create an empty queue for level order traversal
    q = []
    res = []

    # Enqueue Root
    q.append(root)
    curr_level = 0

    while q:
        len_q = len(q)
        res.append([])

        for _ in range(len_q):
            # Add front of queue and remove it from queue
            node = q.pop(0)
            res[curr_level].append(node.data)

            # Enqueue left child
            if node.left is not None:
                q.append(node.left)

            # Enqueue right child
            if node.right is not None:
                q.append(node.right)
        curr_level += 1
    return res



