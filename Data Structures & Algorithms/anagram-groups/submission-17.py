class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #freqlist:[] of words 

        freqlist = {}
        for word in strs:
            chars = [0]*26
            for c in word:
                chars[ord(c)-ord('a')]+=1
            chars = tuple(chars)
            if chars in freqlist:
                freqlist[chars].append(word)
            else:
                freqlist[chars] = [word]
        return list(freqlist.values())
            