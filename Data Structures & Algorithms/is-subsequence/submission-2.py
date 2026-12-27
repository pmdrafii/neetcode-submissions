class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        res=True
        l=0
        r=0
        count=len(s)
        while l<len(s) and r<len(t):
            if s[l]==t[r]:
                l+=1
                r+=1
                count-=1
            else:
                r=r+1
        return count==0
        
         