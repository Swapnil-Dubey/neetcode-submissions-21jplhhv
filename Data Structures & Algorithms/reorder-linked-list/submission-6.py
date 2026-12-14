# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        curr = head
        count = 0

        while curr:
            curr = curr.next
            count+=1
        

        mid = count//2
        i = 0
        curr = head

        while i<mid:
            curr = curr.next
            i+=1
        secondhalf = curr.next
        curr.next = None

        firsthalf = head


        prev = None
        curr = secondhalf


        while curr:
            next = curr.next
            curr.next = prev
            prev = curr
            curr = next
            
        secondhalf = prev


        res = ListNode()
        head = res
        while firsthalf and secondhalf:
            res.next = firsthalf
            firsthalf = firsthalf.next
            res = res.next

            res.next = secondhalf
            secondhalf = secondhalf.next
            res = res.next
        if firsthalf:
            res.next = firsthalf
        else:
            res.next = secondhalf




