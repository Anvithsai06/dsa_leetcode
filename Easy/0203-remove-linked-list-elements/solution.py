# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeElements(self, head: ListNode | None, val: int) -> ListNode | None:
        if head == None:
            return None
        t=ListNode(head.val)
        temp2=t
        temp=head
        while temp:
            if temp.val!=val:
                nn=ListNode(temp.val)
                temp2.next=nn
                temp2=temp2.next
            temp=temp.next
        return t.next
