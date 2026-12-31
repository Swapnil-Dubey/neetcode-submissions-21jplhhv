# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
    
        #split the list

        curr = head

        n = 0

        while curr:
            n+=1
            curr = curr.next
        
        half = n//2
        mid = head

        for i in range(half):
            mid = mid.next
        firsthalf = head
        secondhalf = mid.next
        mid.next = None

            

        #reverse the second half
        prev = None
        curr = secondhalf

        while curr:
            next = curr.next
            curr.next = prev
            prev = curr
            curr = next
        secondhalf = prev

        #alternatively build thelist (using reordering)
        head = firsthalf
        while firsthalf and secondhalf:
            nextfirsthalf = firsthalf.next
            nextsecondhalf = secondhalf.next

            firsthalf.next = secondhalf
            secondhalf.next = nextfirsthalf

            firsthalf = nextfirsthalf
            secondhalf = nextsecondhalf
        


