#We traverse the tree level by level, 
# compute the sum for each level, and keep track of the level with the maximum sum.


from collections import deque
class Solution:
      
    def maxLevelSum(self, root):
        if root==None:
            return 0

        q=deque([root]) # Initialy insert root node in the queue
        level=0         # Intial level 0
        max_sum=float('-inf') 
        max_level=0    # that will store level for max level sum 

        while q:      # while Queue not empty
            level+=1
            level_sum=0  # that will help to store level wise sum 
            size=len(q)  # return size of queue

            for _ in range(size):
                node=q.popleft() # take node from the front of queue
                level_sum+=node.val

                # insert node left and right subtree 
                if node.left:  
                    q.append(node.left)
                if node.right:
                    q.append(node.right) 

            # compare to set max sum with level     
            if level_sum>max_sum:
                max_sum=level_sum
                max_level=level

        return max_level        
