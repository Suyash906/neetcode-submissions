"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:

        if not node:
            return None
        
        
        node_to_clone = {}

        def clone(node):
            if node not in node_to_clone:
                node_to_clone[node] = Node(node.val)
            return node_to_clone[node]
            

        
        queue = deque([node])
        visited = set([node])
        while queue:
            curr = queue.popleft()
            if not curr:
                continue
            copy_node = clone(curr)
            
            if curr.neighbors:
                if not copy_node.neighbors:
                    copy_node.neighbors = []
                for neighbor in curr.neighbors:
                    if neighbor:
                        copy_node.neighbors.append(clone(neighbor))
                        if neighbor not in visited:
                            queue.append(neighbor)
                            visited.add(neighbor)


        return node_to_clone[node]



        