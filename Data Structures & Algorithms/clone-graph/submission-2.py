"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        hashMap = {}

        def clone(node):
            if not node:
                return None
            if node in hashMap:
                return hashMap[node]

            newNode=Node(node.val)
            hashMap[node] = newNode
            for neighbors in node.neighbors:
                newNode.neighbors.append(clone(neighbors))
            
            return newNode
        return clone(node)



        