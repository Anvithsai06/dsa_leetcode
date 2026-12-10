# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:
        if left==right:
            return head
        temp=head
        e=s=b=None
        c=1
        while temp:
            if c == left:
                s=temp
            if c == left-1:
                b=temp
            if c == right:
                e=temp
                a=e.next
                break
            c+=1
            temp=temp.next
        curr=s
        e.next=None
        prev=None
        while curr:
            nxt=curr.next
            curr.next=prev
            prev=curr
            curr=nxt
        if b:
            b.next = prev
        else:
            head = prev
        s.next = a
        return head
