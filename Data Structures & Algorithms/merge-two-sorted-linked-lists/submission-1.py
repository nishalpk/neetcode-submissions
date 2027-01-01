# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        h = temp = ListNode()
        while list1 and list2:
            l1,l2 = list1.next,list2.next
            if list1.val>list2.val:
                temp.next=list2
                list2 = l2
            else:
                temp.next = list1
                list1 = l1
            temp = temp.next
        
        temp.next = list1 or list2
        return h.next