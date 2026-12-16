# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeInBetween(self, list1: Optional[ListNode], a: int, b: int, list2: Optional[ListNode]) -> Optional[ListNode]:
        curr = list1
        count = 0

        while count<a-1:
            curr = curr.next
            count+=1
        restofl1 = curr.next
        count2 = count

        while count2<b:
            restofl1 = restofl1.next
            count2+=1
        curr.next = list2
        while curr.next!=None:
            curr = curr.next
        curr.next = restofl1

        return list1



        