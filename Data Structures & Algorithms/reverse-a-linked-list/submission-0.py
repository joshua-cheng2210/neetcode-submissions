# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # initiation
        if head == None:
            return None

            # set the first head .next to None
        
        # prevNode = head
        # nextNode = head.next
        # firstNode.next = None

        prevNode = None
        currNode = head


        while currNode:
            nextNode = currNode.next
            currNode.next = prevNode
            prevNode = currNode
            currNode = nextNode

        return prevNode

# a.val
# a.next = b

# b.val
# b.next = c
