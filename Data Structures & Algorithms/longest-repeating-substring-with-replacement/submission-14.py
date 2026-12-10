class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        #max window size such that: other chars count in window<=k
            #   max freq char count in window +other chars count in window = total chars count in window
            #   totalcharsinwindow-maxfreqcharcoun in window = othercharscountin window <=k


        if s is None or s=='':
            return 0

        
        charfreqinwindow = {} #char:freq

        l = 0
        r = 0

        res = 1 #window size
        currmaxchar = s[0]


        while r<len(s):

            if s[r] in charfreqinwindow:
                charfreqinwindow[s[r]]+=1
            else:
                charfreqinwindow[s[r]] = 1
            
            if charfreqinwindow[currmaxchar]<charfreqinwindow[s[r]]:
                currmaxchar = s[r]
            
            windowsize = r-l+1

            while l<r and r-l+1-charfreqinwindow[currmaxchar]>k:
                charfreqinwindow[s[l]]-=1
                l+=1

                #calc the new currmaxchar
                curr_max = 0
                curr_max_char = ''
                for char in charfreqinwindow:
                    if charfreqinwindow[char]>curr_max:
                        curr_max = charfreqinwindow[char]
                        curr_max_char = char
                currmaxchar = curr_max_char
                
                    
            
            res = max(res, r-l+1)



            r+=1
        return res
        
        


