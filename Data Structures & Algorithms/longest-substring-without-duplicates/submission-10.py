class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        #substring is congiguous so lets use two pointer approach, expanding until we see a duplicate
        l = 0
        r = 0
        currentwindow = dict()
        res = 0

        while r<len(s):
            while s[r] in currentwindow and currentwindow[s[r]]>0:
                currentwindow[s[l]]-=1
                l+=1
            currentwindow[s[r]] = currentwindow.get(s[r],0)+1
            res = max(res,r-l+1)
            r+=1
        return res

        