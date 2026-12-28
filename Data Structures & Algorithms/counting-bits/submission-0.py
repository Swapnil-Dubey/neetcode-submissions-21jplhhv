class Solution:
    def countBits(self, n: int) -> List[int]:
        res = [i for i in range(n+1)]
        currcount = 0
        for i in res:
            while res[i]!=0:
                currcount+=res[i]%2
                res[i] = res[i]>>1
            res[i] = currcount
            currcount = 0
        return res

