# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        if head is None or head.next is None:
            return head
        temp=head
        c=0
        while temp:
            c+=1
            temp=temp.next
        k=k%c
        if k==0:
            return head
        for i in range(k):
            temp=head
            prev=last=None
            while temp:
                prev=last
                last=temp
                temp=temp.next
            prev.next=None
            last.next=head
            head=last
        return head
