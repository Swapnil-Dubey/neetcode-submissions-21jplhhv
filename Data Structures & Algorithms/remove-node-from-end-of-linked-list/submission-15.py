# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        lengthoflist = 0
        curr = head
        while curr:
            curr = curr.next
            lengthoflist+=1

        if lengthoflist == n:
            return head.next

        i = 1
        curr = head
        while i<lengthoflist-n:
            curr = curr.next
            i+=1
        curr.next = curr.next.next
        return head
        