class Solution:
    def suggestedProducts(self, products: List[str], searchWord: str) -> List[List[str]]:
        products.sort()


        l = 0
        r = len(products)-1

        res = []
        currstr = ""


        for char in searchWord:
            currstr+=char

            while l<=r and not products[l].startswith(currstr):
                l+=1
            while l<=r and not products[r].startswith(currstr):
                r-=1

            if l<=r and products[l].startswith(currstr) and products[r].startswith(currstr):
                if r-l+1>3:
                    res.append(products[l:l+3])
                else:
                    res.append(products[l:r+1])
            else:
                res.append([])
        return res





