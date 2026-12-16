class Solution:
    def suggestedProducts(self, products: List[str], searchWord: str) -> List[List[str]]:
        
        products.sort()

        l = 0
        r = len(products)-1
        currword = ""
        res = []
        for c in searchWord:
            currword+=c

            while l<=r and products[l][0:len(currword)]!=currword:
                l+=1
            while l<=r and products[r][0:len(currword)]!=currword:
                r-=1
            if not l<=r or not products[l][0:len(currword)]==currword or not products[r][0:len(currword)]==currword:
                res.append([])
            else:
                if r+1-l>3:
                    res.append(products[l:l+3])
                else:
                    res.append(products[l:r+1])
        return res
                
            


