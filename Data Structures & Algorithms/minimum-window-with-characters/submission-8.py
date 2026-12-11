class Solution:
    def minWindow(self, s: str, t: str) -> str:
        # have and need tracked (ints that compare whether number of conditions we need are matched 
        #with the number ofconditions we have)

        #have hashmap: chars we have:freq
        #need hashmap: chars we need:freq

        havemap = {}
        needmap = {}
        res = ""

        for c in t:
            if c in needmap:
                needmap[c]+=1
            else:
                needmap[c] = 1

        havecount = 0
        needcount = len(needmap)

        l = 0
        r = 0

        while r<len(s):
            if s[r] in needmap:
                if s[r] in havemap:
                    if havemap[s[r]]==needmap[s[r]]-1:
                        havecount+=1
                    havemap[s[r]]+=1
                else:
                    havemap[s[r]] = 1
                    if havemap[s[r]]==needmap[s[r]]:
                        havecount+=1
                
            if havecount==needcount:
                if not res or r-l+1<len(res):
                    res = s[l:r+1]
                #now we shrink (move l up until this condition isnt met)
                while havecount==needcount:
                    if not res or r-l+1<len(res):
                        res = s[l:r+1]
                    if s[l] in havemap:
                        havemap[s[l]]-=1

                        if havemap[s[l]]<needmap[s[l]]:
                            havecount-=1

                    l+=1
                

                        
            

            r+=1
        return res




