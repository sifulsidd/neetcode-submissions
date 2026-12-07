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
        # create a hashmap to keep all the nodes but they dont point anywhere
        hash = {None:None}
        curr = head
        while curr:
            copy = Node(curr.val)
            hash[curr] = copy
            curr = curr.next
        
        # the second loop goes through each of the elements and updates their next and random values 
        curr = head
        while curr:
            copy = hash[curr]
            # the hash[curr.next] is the next node that it points to 
            copy.next = hash[curr.next]
            # hash[curr.random] is the random node it points to 
            copy.random = hash[curr.random] 
            curr = curr.next 
        return hash[head]
