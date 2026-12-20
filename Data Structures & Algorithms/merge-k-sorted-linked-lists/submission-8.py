# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # merge 2 at each step
        if len(lists) == 0:
            return None

        while len(lists)>1:
            curr = []
            for i in range(0,len(lists),2):
                if len(lists)%2==1:
                    if i ==len(lists)-1:
                        curr.append(lists[i])
                        continue
                        
                firstlist= lists[i]
                secondlist = lists[i+1] #what if theres odd number of lists


                newhead = ListNode()
                res = newhead

                while firstlist and secondlist:
                    if firstlist.val>secondlist.val:
                        newhead.next = secondlist
                        newhead = newhead.next
                        secondlist = secondlist.next
                    else:
                        newhead.next = firstlist
                        newhead = newhead.next
                        firstlist = firstlist.next

                if firstlist:
                    newhead.next = firstlist
                else:
                    newhead.next = secondlist
                curr.append(res.next)
            lists = curr
        return lists[0]

