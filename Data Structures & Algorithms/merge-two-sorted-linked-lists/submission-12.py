# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        stack = []
        elemnt1 = list1
        elemnt2 = list2

        while not (elemnt1 == None and elemnt2 == None):
            if elemnt2 == None or (elemnt1 != None and elemnt1.val <= elemnt2.val):
                stack.append(elemnt1)
                elemnt1 = elemnt1.next

            elif elemnt1 == None or (elemnt2 != None and elemnt2.val <= elemnt1.val):
                stack.append(elemnt2)
                elemnt2= elemnt2.next

        next = None
        for curr in reversed(stack):
            curr.next = next
            next = curr

        if len(stack) == 0:
            return None
        return stack[0]