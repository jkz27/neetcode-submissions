
class Node:
    def __init__(self, key: int, val: int):
        self.key = key
        self.val = val
        self.prev, self.next = None, None


class LRUCache:
    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = {} # map key to nodes
        self.left, self.right = Node(0,0), Node(0,0)
        # Left = LRU, right = MRU
        self.left.next = self.right
        self.right.prev = self.left

    # Add node to the tail of the linkedlist as MRU
    def addNode(self, node):
        prev, next = self.right.prev, self.right
        prev.next, next.prev = node, node
        node.next, node.prev = next, prev 

    # Remove node from linkedlist 
    def removeNode(self, node):
        prev, next = node.prev, node.next
        prev.next, next.prev = next, prev


    def get(self, key: int) -> int:
        if key in self.cache:
            # Update to MRU
            Node = self.cache[key]
            self.removeNode(Node)
            self.addNode(Node)
            return self.cache[key].val
        return -1
        

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.removeNode(self.cache[key])
        node = Node(key,value)
        self.addNode(node)
        self.cache[key] = node
        # Update to MRU
        if len(self.cache) > self.cap:
            # Evict LRU
            lru = self.left.next
            self.removeNode(lru)
            del self.cache[lru.key]


# Attempt 2 — Original Thought Process
# Preserve my original reasoning and code without rewriting.

# Intuition
"""
1. Use a hashmap to document key value, value is the node
2. Use a doubley linkedlist to track LRU and MRU
3. Create Node class, and add and remove functions


"""

# Approach:
# Algo
"""

"""

# Time
"""

"""

# Space
"""

"""
