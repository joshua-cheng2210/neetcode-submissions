# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # bruteforce
        # have 2 pointers where the front pointer would keep going to the next node while checking its the same as the back pointer
        #  O(n^2)

        # time = O(n), space O(n)
        # # initiation
        # seen = dict()

        # # iteration
        # while head != None:
        #     # print(seen)
        #     if head in seen:
        #         return True
        #     else:
        #         seen[head] = 1
        #         head = head.next
        
        # return False
        
        # initiation
        fast = head
        slow = head
        
        # iteration
        while slow and fast:
            slow = slow.next
            fast = fast.next
            if slow == None or fast == None:
                return False
            fast = fast.next
            if fast == None:
                return False

            if slow == fast:
                return True
        
        return False