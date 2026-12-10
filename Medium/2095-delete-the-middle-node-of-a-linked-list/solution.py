# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def deleteMiddle(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        temp=head
        c=0
        while temp:
            c+=1
            temp=temp.next
        c=c/2
        temp=head
        prev=None
        while c and temp:
            prev=temp
            temp=temp.next
            c-=1
        if prev is not None:
            prev.next=temp.next
        else:
            return head.next
        return head
