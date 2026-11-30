# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        index = -1
        if not head:
            return False
        f = s = head
        while f and s:
            index +=1
            print(f.val,s.val)
            if f == s and index!=0:
                return True
            if f.next:
                f = f.next.next
            else:
                return False
            s = s.next
        return False