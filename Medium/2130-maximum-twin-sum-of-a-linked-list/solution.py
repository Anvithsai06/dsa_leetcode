# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: ListNode | None) -> int:
        slow=fast=head
        while fast and fast.next:
            slow=slow.next
            fast=fast.next.next
        curr=slow
        nxt=prev=None
        temp=head
        while curr:
            nxt=curr.next
            curr.next=prev
            prev=curr
            curr=nxt
        m=0
        while prev:
            s=prev.val+temp.val
            prev=prev.next
            temp=temp.next
            m=max(s,m)
        return m
