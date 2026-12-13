class Solution:
    def frequencySort(self, s: str) -> str:
        charfreq = {}

        for c in s:
            if c in charfreq:
                charfreq[c]+=1
            else:
                charfreq[c] = 1
        charfreq = sorted(charfreq.items(), key = lambda x:x[1],reverse = True)
        res = ""
        for c in charfreq:
            if c[1]>1:
                for i in range(c[1]):
                    res+=c[0]
            else:
                res+=c[0]
        return res
