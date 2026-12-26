class Solution:
    def longestPalindrome(self, s: str) -> str:
        # two cases: odd length longst substring
        #starting at each position in the string, expand on both sides until its a palindrome and then store the result
        res = 0
        resstr = ""
        for i in range(len(s)):
            l = i
            r = i
            currlenofpalindrome =0

            while l>=0 and r<=len(s)-1 and s[l]==s[r]:
                currlenofpalindrome = r-l+1
                if currlenofpalindrome>res:
                    resstr = s[l:r+1]
                    res = currlenofpalindrome
                l-=1
                r+=1

        
            currlenofpalindrome = 0
            
            # even length longest substring
            if i!=len(s)-1:
                l = i
                r = i+1
                while l>=0 and r<=len(s)-1 and s[l]==s[r]:
                    currlenofpalindrome = r-l+1 ####### THIS SHOULD COUNT LENGTH OF STR IN WINDOW AND NOT +=1
                    if currlenofpalindrome>res: ############## do this before moving l and r
                        resstr = s[l:r+1]
                        res = currlenofpalindrome
                    l-=1
                    r+=1
                
        return resstr



            





        