class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        r = 0
        if s is None or s == '':
            return 0
        
        res = 1
        curr = s[0]
        seen = set()
        seen.add(s[0])

        while r<len(s)-1:
            r+=1

            while l<r and s[r] in seen:
                seen.remove(s[l])
                l+=1
            seen.add(s[r])
            curr = s[l:r+1]




            res = max(res, len(curr))
        return res