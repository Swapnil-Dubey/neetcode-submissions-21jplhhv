class Solution:
    def isPalindrome(self, s: str) -> bool:
        l = 0
        r = len(s)-1
        s = s.lower()

        while l<=r:
            while l<r and not (48<=ord(s[l])<=57 or 65<=ord(s[l])<=90 or 97<=ord(s[l])<=122):
                l+=1
            while l<r and not (48<=ord(s[r])<=57 or 65<=ord(s[r])<=90 or 97<=ord(s[r])<=122):
                r-=1
            if s[l]!=s[r]:
                return False
            l+=1
            r-=1
        return True

        