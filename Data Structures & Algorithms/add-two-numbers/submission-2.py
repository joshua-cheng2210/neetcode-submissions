# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        # initiation
        output = ListNode()
        head = output

        # iteration

        carried_forward = 0
        while l1 and l2:
            sum_digit = l1.val + l2.val + carried_forward

            if sum_digit < 10:
                output.next = ListNode(sum_digit)
                output = output.next
                carried_forward = 0
            else:
                output.next = ListNode(sum_digit % 10)
                output = output.next
                carried_forward = sum_digit // 10

            l1 = l1.next
            l2 = l2.next

        remaining_node = l1 if l1 else l2
        while remaining_node:
            sum_digit = remaining_node.val + carried_forward

            if sum_digit < 10:
                output.next = ListNode(sum_digit)
                output = output.next
                carried_forward = 0
            else:
                output.next = ListNode(sum_digit % 10)
                output = output.next
                carried_forward = sum_digit // 10

            remaining_node = remaining_node.next


        if carried_forward != 0:
            output.next = ListNode(carried_forward)

        return head.next
