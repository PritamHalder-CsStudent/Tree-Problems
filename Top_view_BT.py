# Top view of Binary traversal 

from collections import deque

class Solution:
    def topView(self, root):
        if not root:
            return []
        
        # Map: HD → node value
        hd_map = {}

        # Queue: stores (node, horizontal distance)
        q = deque([(root, 0)])
        
        while q:
            node, hd = q.popleft()
            
            # Store first node for each horizontal distance
            if hd not in hd_map:
                hd_map[hd] = node.data
            
            # Left child → hd - 1
            if node.left:
                q.append((node.left, hd - 1))
            
            # Right child → hd + 1
            if node.right:
                q.append((node.right, hd + 1))
        
        # Sorting by HD from leftmost to rightmost
        result = []
        for hd in sorted(hd_map.keys()):
            result.append(hd_map[hd])
        
        return result