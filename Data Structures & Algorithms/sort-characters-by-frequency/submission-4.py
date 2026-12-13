class Solution:
    def frequencySort(self, s: str) -> str:
        #char:count
        #count:char

        #then we know count keys are limited in the range 0 to n so instead of sorting just do a loop from 0 to n-1     
        chartocount = {}

        for c in s:
            if c in chartocount:
                chartocount[c]+=1
            else:
                chartocount[c] = 0

        counttochar = {}

        for c in chartocount:
            if chartocount[c] in counttochar:
                counttochar[chartocount[c]].append(c)
            else:
                counttochar[chartocount[c]] = [c]

        print(counttochar)
        res= ""

        for i in range(len(s)-1,-1,-1):
            if i in counttochar:
                print("yes")
                for c in counttochar[i]:
                    for x in range(i+1):
                        res+=c
            else:
                print("no")
        return res
