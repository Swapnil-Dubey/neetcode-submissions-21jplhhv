class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        closetoopen = {'}':'{',']':'[',')':'('}
        for c in s:
            if c not in closetoopen:
                stack.append(c)
            else:
                if not stack:
                    return False
                else:
                    if stack[-1]==closetoopen[c]:
                        stack.pop()
                    else:
                        return False
        if len(stack)!=0:
            return False
        else:
            return True


