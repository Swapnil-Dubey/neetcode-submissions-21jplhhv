class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        setnums = set(nums)
        maxres =0 
        res = 1

        for i in setnums:
            if i-1 in setnums:
                continue
            else: #start of a seq
                curr = i
                while (curr+1) in setnums:
                    res+=1
                    curr+=1
                maxres = max(res, maxres)
                res = 1

        return maxres
        