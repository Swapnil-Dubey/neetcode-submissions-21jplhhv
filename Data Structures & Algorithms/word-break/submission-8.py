class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        dp = {}
        #at each step we have decision to go /match one of the wrods from wordDict
        def dfs(i): #startingat index i can we word break this string(reach i == len(s))
            if i == len(s):
                dp[i] = True
                return True
            if i in dp:
                return dp[i]
            res = False
            for word in wordDict:
                if s[i:i+len(word)] == word:
                    res = dfs(i+len(word)) ###imp as soon as this is true return it
                    if res == True:
                        break
                else:
                    continue
            dp[i] = res
            return dp[i]

        return dfs(0)
