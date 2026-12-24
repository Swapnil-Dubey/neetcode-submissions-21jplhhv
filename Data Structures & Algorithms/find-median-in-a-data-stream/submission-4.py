class MedianFinder:

    def __init__(self):

        #small heap (max heap),  large heap (min heap) where all values in smallheap <= large heap and they are balanced (almost equal number of elements)
        self.smaller = []
        self.larger = []
        

    def addNum(self, num: int) -> None:
        heapq.heappush_max(self.smaller, num)

        if len(self.smaller)-len(self.larger)>1:
            heapq.heappush(self.larger, heapq.heappop_max(self.smaller))
        
        if len(self.smaller)>=1 and len(self.larger)>=1:
            if self.smaller[0]>self.larger[0]:
            
                smallermax = heapq.heappop_max(self.smaller)
                largermin = heapq.heappop(self.larger)
                heapq.heappush_max(self.smaller, largermin)
                heapq.heappush(self.larger, smallermax)
        

        

    def findMedian(self) -> float:
        if len(self.smaller) == 0 and len(self.larger) == 0:
            return 0
        if len(self.smaller) == 0:
            return self.larger[0]
        elif len(self.larger) == 0:
            return self.smaller[0]
        
        if len(self.smaller)-len(self.larger)==0:
            return (self.smaller[0]+self.larger[0])/2
        else:
            if len(self.smaller)>len(self.larger):
                return self.smaller[0]
            else:
                return self.larger[0]
        
        