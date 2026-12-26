"""
# Definition for a Node.
"""
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        # initiation
        if head == None:
            return None

        output = Node(x = head.val, next = None, random = None)
        root_output = output
        ori_copy = dict()
        curr = head

        # iteration
        while curr:
            output.next = Node(x = curr.val, next = None, random = None)

            ori_copy[curr] = output.next # [original] = copy address

            output = output.next
            curr = curr.next

        output = root_output.next
        curr = head

        while curr:
            ori_copy[curr].random = ori_copy[curr.random] if curr.random else None
            # copy --> original --> original's random --> original's copy
            # output = output.next
            curr = curr.next
        
        return root_output.next
        # time complexity: O(n)
        # space complexity: O(n)
        