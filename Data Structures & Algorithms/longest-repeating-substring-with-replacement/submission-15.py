class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        l = 0
        r = 0

        window = {}
        res =0 


        while r<len(s):
            window[s[r]] = window.get(s[r], 0)+1

            while (r-l+1)-max(window.values())>k and l<r:
                window[s[l]]-=1
                l+=1
            res = max(res, r-l+1)
            r+=1
        return res

        