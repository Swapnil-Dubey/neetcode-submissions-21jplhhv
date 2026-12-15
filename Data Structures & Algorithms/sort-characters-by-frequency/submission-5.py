class Solution:
    def frequencySort(self, s: str) -> str:
        #d1 = char:freq
        #d2 = freq:[char]

        #then order the d2 by freq and build list of strs then join at the end


        d1 = {}
        for c in s:
            if c in d1:
                d1[c]+=1
            else:
                d1[c] = 1
        d2 = {}
        for c in d1:
            if d1[c] in d2:
                d2[d1[c]].append(c)
            else:
                d2[d1[c]] = [c]

        resstr = []


        d2 = dict(sorted(d2.items(), reverse= True))

        for freq in d2:
            for c in d2[freq]:
                for i in range(freq):
                    resstr.append(c)
        return "".join(resstr)
        
