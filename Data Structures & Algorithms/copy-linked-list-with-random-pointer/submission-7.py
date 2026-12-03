"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        # create a deep copy of the list
        # somehow make a random poniter

        # two pass
        cur = head
        oldtocopy = {None: None}

        while cur:
            oldtocopy[cur] = Node(0)
            oldtocopy[cur].val = cur.val
            cur = cur.next
        
        cur = head
        while cur:
            oldtocopy[cur].next = oldtocopy[cur.next]
            oldtocopy[cur].random = oldtocopy[cur.random]
            cur = cur.next
        
        return oldtocopy[head]
        

