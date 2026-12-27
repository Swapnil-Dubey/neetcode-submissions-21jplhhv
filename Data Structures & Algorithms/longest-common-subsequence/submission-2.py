class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        
        dp = {}
        def dfs(i,j): # i is index of text1, j is index of text 2: starting at each of these indices that are teh longest common subsrquence starting at i and j
            if (i,j) in dp:
                return dp[(i,j)]
            if i<0 or i>len(text1)-1 or j<0 or j>len(text2)-1:
                dp[(i,j)] = 0
                return 0
            if text1[i] == text2[j]:
                dp[(i,j)] =1+dfs(i+1, j+1)
                return dp[(i,j)]
            else:
                dp[(i,j)]= max(dfs(i+1, j), dfs(i,j+1))
                return dp[(i,j)]
            
        return dfs(0,0)
