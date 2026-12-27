class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:   
        res=""
        n=len(word1)
        m=len(word2)
        i=0
        j=0
        while i<n or j<m:
            if i<n:
                res=res+word1[i]
            if j<m:
                res=res+word2[j]
            i=i+1
            j=j+1
        return res            