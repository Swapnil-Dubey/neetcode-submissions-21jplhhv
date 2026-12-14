class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        #dest = len(cost).   0 indexed

        #input: cost[i] at each step ith index
        #output min cost to reach top of staircase

        #constraints: we can start at 0 or 1th index floor and take i+1 and i+2th step
        #           2<=costlen<=100
        #           cost is always +ve or zero


        #run through examples:
            #cost [1,2,3]: we can start at 0th index(1) -> reach 1th index(2) ->reach dest - cost = 3
            #or we can start at 0th index(1) -> reach 2th index(3) ->reach dest - cost = 4
            #or we can start at 1th index (2) -> take step to 2th (3) then dest - cost = 5
            #or we can start at 1th index (2) -> take step to dest - cost = 2 -> in this case cost is min so res = 2


        # so we see repeated work, and since we want minimum theres only one optimal way to go from 2th index to dest
        #and also 1 optimal way to go from 1th index to dest
        #and so on.....


        #pattern = dp

        # at start we have two choices: start at 0th or 1th
        #at each step total cost best case so far = min(cost from i-1th, cost from i-2th)

        seen = {} # stores cases seen so far

        def dfs(i): #return the total cost best case so far to reach this step
            if i == 0 or i==1:
                return 0

            if i in seen:
                return seen[i]
            

            fromlaststep = dfs(i-1) + cost[i-1] #cost to reach ith step cheapest
            fromsecondlaststep = dfs(i-2) + cost[i-2]

            if fromlaststep>fromsecondlaststep:
                seen[i] = fromsecondlaststep
                return fromsecondlaststep
            else:
                seen[i] = fromlaststep
                return fromlaststep

        return dfs(len(cost))



        
