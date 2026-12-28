# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        curr = head
        prev = None
        while curr!=None:
            # print("it")
            # print(curr.val)
            # if prev!=None:
            #     print(prev.val)
            t = curr.next
            curr.next = prev
            prev = curr
            if t==None:
                break
            curr = t
            

        return curr