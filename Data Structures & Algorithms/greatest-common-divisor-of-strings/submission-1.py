class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        l1 = len(str1)
        l2 = len(str2)

        smallerstr = str1 if l1<l2 else str2

        for i in range(len(smallerstr)-1,-1,-1):
            curr = smallerstr[0:i+1]
            if l1%len(curr)==0 and l2%len(curr)==0:
                if curr*(l1//len(curr)) == str1 and curr*(l2//len(curr)) == str2:
                    return curr
                else:
                    continue


        return ""