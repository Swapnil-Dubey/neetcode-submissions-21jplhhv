class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        # we wanna have 2 people such that their combined weights are as close to the limits as we possibly can
        people.sort()

        # two pointer appch
        l = 0
        r = len(people)-1
        res = 0

        while l<=r:
            if people[l]+people[r]<=limit:
                l+=1
                r-=1
            else:
                r-=1
            res+=1
        return res

