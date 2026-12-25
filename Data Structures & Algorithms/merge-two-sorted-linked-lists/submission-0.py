# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # iterate through both of the list

        # initiation
        if list1 == None:
            return list2
        if list2 == None:
            return list1
        if list1.val < list2.val:
            output = list1
            list1 = list1.next
        else:
            output = list2
            list2 = list2.next

        head = output

        # iteration
        while list1 != None or list2 != None:
            if list1 == None:
                output.next = list2
                return head
            if list2 == None:
                output.next = list1
                return head
            if list1.val < list2.val:
                output.next = list1
                output = output.next
                list1 = list1.next
            else:
                output.next = list2
                output = output.next
                list2 = list2.next



        